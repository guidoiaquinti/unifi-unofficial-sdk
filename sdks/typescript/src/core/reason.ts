/** What went wrong, in words. `fetch` puts it in `cause`, and a host with several addresses gives several errors. */
export function reason(error: unknown): string {
  if (!(error instanceof Error)) return String(error);
  if (error.cause instanceof Error) return reason(error.cause);
  if (error instanceof AggregateError && error.errors.length > 0) return reason(error.errors[0]);
  return error.message || error.name;
}

/**
 * Remove the API key from what the server said, because programs log errors. JSON can write each character in
 * several ways.
 */
export function hideKey(text: string, key: string): string {
  const pattern = Array.from(key, (char) => {
    const code = char.charCodeAt(0).toString(16);
    return `(?:\\\\u00(?:${code}|${code.toUpperCase()})|\\\\?\\x${code})`;
  });
  return text.replace(new RegExp(pattern.join(""), "g"), "***");
}
