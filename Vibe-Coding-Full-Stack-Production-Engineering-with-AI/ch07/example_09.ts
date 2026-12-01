export function setBounded<K, V>(cache: Map<K, V>, key: K, val: V, max = 1000): void {
  if (cache.has(key)) cache.delete(key);
  cache.set(key, val);
  if (cache.size > max) {
    const oldest = cache.keys().next().value;
    if (oldest !== undefined) cache.delete(oldest);
  }
}
