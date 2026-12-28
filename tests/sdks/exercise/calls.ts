export type Args = Record<string, unknown>;

export interface Case {
  service: string;
  operation: string;
  mode: string;
  key: string;
  args: Args;
}

export const UPLOAD = { data: new TextEncoder().encode("file data"), filename: 'a "b".png', contentType: "image/png" };

export async function first<T>(stream: AsyncGenerator<T>): Promise<T | undefined> {
  for await (const event of stream) return event;
  return undefined;
}

export async function collect<T>(items: AsyncGenerator<T>): Promise<T[]> {
  const result: T[] = [];
  for await (const item of items) result.push(item);
  return result;
}

interface Service<C> {
  local?: (options: { baseUrl: string; apiKey: string }) => C;
  cloud: (options: { baseUrl: string; apiKey: string; consoleId: string }) => C;
}

export function open<C>(service: Service<C>, baseUrl: string, test: Case): C {
  const options = { baseUrl, apiKey: test.key };
  return test.mode === "local" ? service.local!(options) : service.cloud({ ...options, consoleId: "AB12:34" });
}
