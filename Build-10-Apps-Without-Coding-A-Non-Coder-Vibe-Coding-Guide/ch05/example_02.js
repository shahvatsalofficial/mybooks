export async function withBackoff(fn, maxRetries = 3, baseMs = 2000) {
  for (let attempt = 1; attempt <= maxRetries; attempt++) {
    try {
      return await fn();
    } catch (err) {
      if (attempt === maxRetries) throw err;
      const jitter = Math.floor(Math.random() * 500);
      const waitMs = baseMs * Math.pow(2, attempt - 1) + jitter;
      console.log(`[retry] attempt=${attempt} waitMs=${waitMs} reason=${err.message}`);
      await new Promise((res) => setTimeout(res, waitMs));
    }
  }
}
