export type ErrorKind =
  | "configuration"
  | "authentication"
  | "permission"
  | "not_found"
  | "rate_limit"
  | "server"
  | "api"
  | "timeout"
  | "transport"
  | "decode"
  | "pagination";

/** Every error thrown by this SDK. Use `kind` to decide how to react. */
export class UnifiError extends Error {
  override readonly name: string = "UnifiError";

  constructor(
    readonly kind: ErrorKind,
    message: string,
  ) {
    super(message);
  }
}

export interface ApiErrorDetails {
  code?: string;
  traceId?: string;
  /** Delay requested by the server, in seconds. */
  retryAfter?: number;
  body: string;
}

/** The API returned an error response. */
export class ApiError extends UnifiError {
  override readonly name = "ApiError";
  readonly code: string | undefined;
  readonly traceId: string | undefined;
  readonly retryAfter: number | undefined;
  readonly body: string;

  constructor(
    readonly status: number,
    readonly reason: string,
    details: ApiErrorDetails,
  ) {
    super(kindOf(status), `HTTP ${status}: ${reason}${details.code ? ` (code ${details.code})` : ""}`);
    this.code = details.code;
    this.traceId = details.traceId;
    this.retryAfter = details.retryAfter;
    this.body = details.body;
  }
}

function kindOf(status: number): ErrorKind {
  if (status === 401) return "authentication";
  if (status === 403) return "permission";
  if (status === 404) return "not_found";
  if (status === 429) return "rate_limit";
  return status >= 500 ? "server" : "api";
}

/** Build the error for a response. Services name these fields differently, so each has a fallback. */
export function apiError(status: number, statusText: string, retryAfter: string | null, text: string): ApiError {
  let data: Record<string, unknown> = {};
  try {
    const parsed: unknown = JSON.parse(text);
    if (parsed !== null && typeof parsed === "object") data = parsed as Record<string, unknown>;
  } catch {
    // The body is not JSON. It stays available as text.
  }
  const find = (...names: string[]): string | undefined => {
    const values = names.map((name) => data[name]);
    const found = values.find((value) => typeof value === "number" || (typeof value === "string" && value !== ""));
    return found === undefined ? undefined : String(found);
  };
  const code = find("code", "name");
  const traceId = find("traceId", "requestId");
  const wait = parseRetryAfter(retryAfter);
  return new ApiError(status, find("message", "error") ?? (statusText || "request failed"), {
    body: text.slice(0, 4096),
    ...(code === undefined ? {} : { code }),
    ...(traceId === undefined ? {} : { traceId }),
    ...(wait === undefined ? {} : { retryAfter: wait }),
  });
}

function parseRetryAfter(value: string | null): number | undefined {
  if (!value) return undefined;
  if (/^\d+$/.test(value.trim())) return Number(value);
  const when = Date.parse(value);
  return Number.isNaN(when) ? undefined : Math.max(0, (when - Date.now()) / 1000);
}
