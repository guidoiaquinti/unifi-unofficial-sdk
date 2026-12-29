import { UnifiError, apiError } from "./errors.js";
import { RETRY_STATUSES, type StreamTarget, type Transport, sleep } from "./http.js";
import { hideKey, reason } from "./reason.js";

const MAX_MESSAGE = 16 * 1024 * 1024;
const KEEP_ALIVE = 30_000;
const MAX_WAITING = 16;

export interface StreamOptions {
  /** Aborting ends the stream without an error. */
  signal?: AbortSignal;
}

/**
 * Yields events until the caller stops iterating. A lost connection is opened again, up to the
 * retry limit in a row. Events sent while it was down are lost.
 */
export async function* openStream<T>(
  transport: Transport,
  path: string,
  query: Record<string, unknown>,
  options: StreamOptions = {},
): AsyncGenerator<T, void, undefined> {
  const target = transport.streamTarget(path, query);
  const { retry } = target;
  for (let failures = 0; ; failures += 1) {
    let error: UnifiError;
    try {
      for await (const message of connect(target, options.signal)) {
        failures = 0;
        yield parse(message) as T;
      }
      error = new UnifiError("transport", "the server closed the event stream");
    } catch (cause) {
      if (options.signal?.aborted) return;
      if (!(cause instanceof Refused)) throw cause;
      if (!cause.retry) throw cause.error;
      error = cause.error;
    }
    if (options.signal?.aborted) return;
    if (failures >= retry.maxRetries) throw error;
    try {
      await sleep(Math.random() * Math.min(retry.maxDelay, retry.baseDelay * 2 ** failures), options.signal);
    } catch {
      return;
    }
  }
}

class Refused extends Error {
  constructor(
    readonly error: UnifiError,
    readonly retry: boolean,
  ) {
    super(error.message);
  }
}

function parse(message: string): unknown {
  try {
    return JSON.parse(message);
  } catch {
    throw new UnifiError("decode", "an event is not valid JSON");
  }
}

/** The WebSocket library is loaded only when a stream is opened. */
async function* connect(target: StreamTarget, signal?: AbortSignal): AsyncGenerator<string, void, undefined> {
  const { WebSocket } = await import("ws");
  signal?.throwIfAborted();
  const socket = new WebSocket(target.url, {
    headers: target.headers,
    handshakeTimeout: target.timeout,
    maxPayload: MAX_MESSAGE,
    followRedirects: false,
    ...(target.ca === undefined ? {} : { ca: target.ca }),
  });
  const queue: string[] = [];
  let failure: Refused | undefined;
  let closed = false;
  let wake = () => {};
  const finish = (error?: Refused) => {
    failure ??= error;
    closed = true;
    wake();
  };
  const abort = () => finish();
  signal?.addEventListener("abort", abort, { once: true });
  // Without this, a console that loses power leaves the stream waiting forever.
  socket.on("upgrade", (response) => response.socket.setKeepAlive(true, KEEP_ALIVE));
  socket.on("message", (data) => {
    queue.push(data.toString());
    if (queue.length >= MAX_WAITING) socket.pause(); // The program is slower than the console.
    wake();
  });
  socket.on("close", () => finish());
  socket.on("error", (error) => {
    const timedOut = error.message.includes("handshake has timed out");
    const kind = timedOut ? "timeout" : "transport";
    const text = `the event stream was interrupted or did not open: ${reason(error)}`;
    finish(new Refused(new UnifiError(kind, text), true));
  });
  socket.on("unexpected-response", (_request, response) => {
    const chunks: Buffer[] = [];
    const status = response.statusCode ?? 0;
    const done = () => {
      const hide = (text: string) => hideKey(text, target.headers["X-API-Key"]!);
      const retryAfter = response.headers["retry-after"] ?? null;
      const text = hide(Buffer.concat(chunks).toString());
      const error = apiError(status, hide(response.statusMessage ?? ""), retryAfter, text);
      finish(new Refused(error, RETRY_STATUSES.has(status)));
    };
    response.on("data", (chunk: Buffer) => chunks.push(chunk));
    response.on("end", done);
    response.on("error", done);
    setTimeout(done, target.timeout).unref(); // The handshake's own timeout only notices silence.
  });
  try {
    for (;;) {
      const message = queue.shift();
      if (queue.length === 0 && socket.isPaused) socket.resume();
      if (message !== undefined) yield message;
      else if (closed) break;
      else await new Promise<void>((resolve) => (wake = resolve));
    }
    if (failure) throw failure;
  } finally {
    signal?.removeEventListener("abort", abort);
    socket.on("error", () => {}); // Closing a socket that never opened reports an error.
    socket.terminate();
  }
}
