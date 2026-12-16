const buckets = new Map<string, number[]>();

export function checkRateLimit(key: string, limit = 60, windowMs = 60_000) {
  const now = Date.now();
  const recent = (buckets.get(key) ?? []).filter((ts) => now - ts < windowMs);
  if (recent.length >= limit) {
    const retryAfter = Math.ceil((windowMs - (now - recent[0])) / 1000);
    return { allowed: false, remaining: 0, retryAfter };
  }
  recent.push(now);
  buckets.set(key, recent);
  return { allowed: true, remaining: limit - recent.length, retryAfter: 0 };
}
