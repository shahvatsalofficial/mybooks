export async function checkUserQuota(store, userId, dailyLimit = 20000) {
  const today = new Date().toISOString().slice(0, 10);
  const key = `quota:${userId}:${today}`;
  const used = Number((await store.get(key)) || 0);
  const ratio = used / dailyLimit;
  if (ratio >= 1.0) return { allowed: false, used, remaining: 0 };
  if (ratio >= 0.8) console.log(`[WARN_80_PCT] user=${userId} used=${used}/${dailyLimit}`);
  return { allowed: true, used, remaining: dailyLimit - used };
}
