import { UnifiError } from "./errors.js";

interface TokenPage<T> {
  data?: Array<T | null> | null;
  nextToken?: string | null;
}

interface OffsetPage<T> {
  data?: Array<T | null> | null;
  offset?: number;
}

export async function* iterateToken<T>(
  fetchPage: (token: string | undefined) => Promise<TokenPage<T>>,
): AsyncGenerator<T, void, undefined> {
  const seen = new Set<string>();
  let token: string | undefined;
  for (;;) {
    const page = await fetchPage(token);
    for (const item of page.data ?? []) if (item !== null) yield item;
    if (!page.nextToken) return;
    token = page.nextToken;
    if (seen.has(token)) throw new UnifiError("pagination", "the server returned the same page token twice");
    seen.add(token);
  }
}

export async function* iterateOffset<T>(
  fetchPage: (offset: number) => Promise<OffsetPage<T>>,
  totalField?: string,
): AsyncGenerator<T, void, undefined> {
  let offset = 0;
  for (;;) {
    const page = await fetchPage(offset);
    const items = page.data ?? [];
    if (items.length > 0 && page.offset !== undefined && page.offset !== offset) {
      throw new UnifiError("pagination", `asked for offset ${offset} but received offset ${page.offset}`);
    }
    for (const item of items) if (item !== null) yield item;
    offset += items.length;
    const total = totalField === undefined ? undefined : (page as Record<string, unknown>)[totalField];
    if (items.length === 0 || (typeof total === "number" && offset >= total)) return;
  }
}
