import type { QueryClient, QueryKey } from "@tanstack/react-query";

export function rollbackOnError<T>(
  client: QueryClient,
  key: QueryKey,
  previous: T | undefined
): void {
  if (previous !== undefined) {
    client.setQueryData<T>(key, previous);
  }
}
