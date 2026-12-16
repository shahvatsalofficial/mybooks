const ratio = used / dailyLimit;
if (ratio >= 1.0) return { allowed: false, used, warning: 'BLOCKED' };
if (ratio >= 0.8) console.log(`[WARN_80_PCT] user=${userId} used=${used}/${dailyLimit}`);
return { allowed: true, used, remaining: dailyLimit - used };
