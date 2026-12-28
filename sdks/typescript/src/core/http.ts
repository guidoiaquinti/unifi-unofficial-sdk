import { ApiError, UnifiError, apiError } from "./errors.js";
import { reason } from "./reason.js";
import { VERSION } from "./version.js";

export const CLOUD_URL = "https://api.ui.com";

export const RETRY_STATUSES = new Set([408, 429, 502, 503, 504]);
const LOOPBACK = new Set(["localhost", "127.0.0.1", "[::1]"]);
const MAX_RETRY_AFTER = 60;

/** Any string. Keeps suggestions for known values while accepting newer ones. */
export type OpenString = string & {};

/** A union value whose type is newer than this SDK. */
export interface UnknownVariant {
  [key: string]: unknown;
}

export interface Download {
  contentType: string | null;
  data: Uint8Array;
}

/** A file to send. */
export interface Upload {
  data: Uint8Array;
  filename: string;
  contentType: string;
}

/** How often reads are retried after transient failures. Writes are never retried. */
export interface RetryPolicy {
  maxRetries: number;
  /** Milliseconds. */
  baseDelay: number;
  /** Milliseconds. */
  maxDelay: number;
}

export interface RequestOptions {
  signal?: AbortSignal;
  /** Milliseconds for each attempt. */
  timeout?: number;
}

export interface ConnectionOptions {
  apiKey: string;
  /** Milliseconds for each attempt. Defaults to 30 seconds. */
  timeout?: number;
  retry?: Partial<RetryPolicy>;
  /** Your own fetch, for example one that trusts a private certificate authority. */
  fetch?: typeof globalThis.fetch;
}

/** A service that runs in the UniFi cloud. */
export interface CloudOptions extends ConnectionOptions {
  /** Only needed for tests or a proxy. */
  baseUrl?: string;
}

/** A console on your network. */
export interface LocalOptions extends ConnectionOptions {
  /** For example `https://unifi.local`. */
  baseUrl: string;
  /** Certificate authority for event streams, in PEM format. For other calls, use `fetch`. */
  ca?: string;
}

/** A console reached through the UniFi cloud. */
export interface ConsoleOptions extends CloudOptions {
  consoleId: string;
}

export interface RequestSpec {
  method: string;
  path: string;
  query?: Record<string, unknown>;
  header?: Record<string, unknown>;
  body?: unknown;
  result: "json" | "bytes" | "empty";
}

/** Encode one path segment. Values that would change the path are refused. */
export function segment(value: string | number | boolean): string {
  const text = String(value);
  if (text === "" || text === "." || text === "..") {
    throw new UnifiError("configuration", `invalid path parameter: ${JSON.stringify(text)}`);
  }
  return encodeURIComponent(text)
    .replace(/[!'()*]/g, (char) => `%${char.charCodeAt(0).toString(16).toUpperCase()}`)
    .replaceAll("%3A", ":");
}

export function checkOrigin(value: string): string {
  let url: URL;
  try {
    url = new URL(value);
  } catch {
    throw new UnifiError("configuration", "baseUrl is not a valid URL");
  }
  if (url.username || url.password || url.search || url.hash || url.pathname !== "/") {
    throw new UnifiError("configuration", "baseUrl must contain only a scheme, host and optional port");
  }
  if (url.protocol !== "https:" && !(url.protocol === "http:" && LOOPBACK.has(url.hostname))) {
    throw new UnifiError("configuration", "baseUrl must use https (http is allowed only for localhost)");
  }
  return url.origin;
}

function consolePrefix(consoleId: string, prefix: string): string {
  if (!/^[A-Za-z0-9:_-]+$/.test(consoleId)) {
    throw new UnifiError("configuration", "consoleId contains unexpected characters");
  }
  return `/v1/connector/consoles/${consoleId}${prefix}`;
}

export function cloudTransport(options: CloudOptions): Transport {
  return new Transport(options.baseUrl ?? CLOUD_URL, "", options);
}

export function localTransport(prefix: string, options: LocalOptions): Transport {
  return new Transport(options.baseUrl, prefix, options, true);
}

export function consoleTransport(prefix: string, options: ConsoleOptions): Transport {
  return new Transport(options.baseUrl ?? CLOUD_URL, consolePrefix(options.consoleId, prefix), options);
}

/** Everything a stream needs to connect. Kept out of `Transport`'s visible properties because it holds the key. */
export interface StreamTarget {
  url: string;
  headers: Record<string, string>;
  ca: string | undefined;
  timeout: number;
  retry: RetryPolicy;
}

/** Sends requests for one service on one connection. Create it through a service client. */
export class Transport {
  readonly #base: string;
  readonly #key: string;
  readonly #timeout: number;
  readonly #retry: RetryPolicy;
  readonly #fetch: typeof globalThis.fetch;
  readonly #ca: string | undefined;
  readonly #streams: boolean;

  constructor(origin: string, prefix: string, options: ConnectionOptions & { ca?: string }, streams = false) {
    if (!/^[\x21-\x7e]+$/.test(options.apiKey)) {
      throw new UnifiError("configuration", "apiKey is empty or contains invalid characters");
    }
    this.#base = checkOrigin(origin) + prefix;
    this.#key = options.apiKey;
    this.#timeout = options.timeout ?? 30_000;
    this.#retry = { maxRetries: 2, baseDelay: 500, maxDelay: 8_000, ...options.retry };
    this.#fetch = options.fetch ?? globalThis.fetch;
    this.#ca = options.ca;
    this.#streams = streams;
  }

  streamTarget(path: string, query: Record<string, unknown>): StreamTarget {
    if (!this.#streams) {
      throw new UnifiError(
        "configuration",
        "event streams need a local connection; the cloud connector is not documented for them",
      );
    }
    return {
      url: this.#base.replace(/^http/, "ws") + path + queryString(query),
      headers: { "X-API-Key": this.#key, "User-Agent": `unifi-unofficial-sdk-typescript/${VERSION}` },
      ca: this.#ca,
      timeout: this.#timeout,
      retry: this.#retry,
    };
  }

  async request<T>(spec: RequestSpec, options: RequestOptions = {}): Promise<T> {
    const response = await this.#send(spec, options);
    if (spec.result === "empty") {
      await response.body?.cancel();
      return undefined as T;
    }
    if (spec.result === "bytes") {
      const data = new Uint8Array(await response.arrayBuffer());
      return { contentType: response.headers.get("content-type"), data } as T;
    }
    try {
      return JSON.parse(await response.text()) as T;
    } catch {
      const reason = response.headers.get("content-type")?.startsWith("text/html")
        ? "the response is a web page, which a console sends if the application is not installed"
        : "the response is not valid JSON";
      throw new UnifiError("decode", `${spec.method} ${spec.path}: ${reason}`);
    }
  }

  async #send(spec: RequestSpec, options: RequestOptions): Promise<Response> {
    const headers = new Headers({
      Accept: spec.result === "bytes" ? "*/*" : "application/json",
      "User-Agent": `unifi-unofficial-sdk-typescript/${VERSION}`,
    });
    for (const [name, value] of Object.entries(spec.header ?? {})) {
      if (value !== undefined && value !== null) headers.set(name, String(value));
    }
    headers.set("X-API-Key", this.#key);
    let body: string | Uint8Array | FormData | undefined;
    if (spec.body instanceof Uint8Array) body = spec.body;
    else if (isUpload(spec.body)) {
      const { data, filename, contentType } = spec.body;
      body = new FormData();
      body.set("file", new Blob([data as BlobPart], { type: contentType }), filename);
    }
    else if (spec.body !== undefined) {
      body = JSON.stringify(spec.body);
      headers.set("Content-Type", "application/json");
    }
    const url = this.#base + spec.path + queryString(spec.query ?? {});
    const retries = spec.method === "GET" || spec.method === "HEAD" ? this.#retry.maxRetries : 0;

    for (let attempt = 0; ; attempt += 1) {
      let delay = Math.random() * Math.min(this.#retry.maxDelay, this.#retry.baseDelay * 2 ** attempt);
      let error: UnifiError;
      try {
        const response = await this.#attempt(url, { method: spec.method, headers, body: body as BodyInit }, options);
        if (response.ok) return response;
        const retryAfter = response.headers.get("retry-after");
        // Programs log errors, so the API key is removed in case the server repeats it.
        const text = (await response.text()).replaceAll(this.#key, "***");
        const failure = apiError(response.status, response.statusText, retryAfter, text);
        if (!RETRY_STATUSES.has(response.status) || (failure.retryAfter ?? 0) > MAX_RETRY_AFTER) throw failure;
        delay = Math.max(delay, (failure.retryAfter ?? 0) * 1000);
        error = failure;
      } catch (cause) {
        if (options.signal?.aborted || cause instanceof ApiError) throw cause;
        const timedOut = cause instanceof DOMException && cause.name === "TimeoutError";
        error = timedOut
          ? new UnifiError("timeout", `${spec.method} ${spec.path}: no response in time`)
          : new UnifiError("transport", `${spec.method} ${spec.path}: ${reason(cause)}`);
      }
      if (attempt >= retries) throw error;
      await sleep(delay, options.signal);
    }
  }

  /** The body is read inside the attempt, so a stalled body also counts as a timeout. */
  async #attempt(url: string, init: RequestInit, options: RequestOptions): Promise<Response> {
    const timeout = AbortSignal.timeout(options.timeout ?? this.#timeout);
    const signal = options.signal ? AbortSignal.any([options.signal, timeout]) : timeout;
    const response = await this.#fetch(url, { ...init, signal, redirect: "manual" });
    const body = await response.arrayBuffer();
    const { status, statusText, headers } = response;
    return new Response([204, 205, 304].includes(status) ? null : body, { status, statusText, headers });
  }
}

function isUpload(body: unknown): body is Upload {
  return typeof body === "object" && body !== null && "data" in body && body.data instanceof Uint8Array;
}

function queryString(values: Record<string, unknown>): string {
  const query = new URLSearchParams();
  for (const [name, value] of Object.entries(values)) {
    for (const item of Array.isArray(value) ? value : [value]) {
      if (item !== undefined && item !== null) query.append(name, String(item));
    }
  }
  const text = query.toString();
  return text ? `?${text}` : "";
}

export function sleep(milliseconds: number, signal?: AbortSignal): Promise<void> {
  return new Promise((resolve, reject) => {
    if (signal?.aborted) return reject(signal.reason);
    const abort = () => {
      clearTimeout(timer);
      reject(signal?.reason);
    };
    const timer = setTimeout(() => {
      signal?.removeEventListener("abort", abort);
      resolve();
    }, milliseconds);
    signal?.addEventListener("abort", abort, { once: true });
  });
}
