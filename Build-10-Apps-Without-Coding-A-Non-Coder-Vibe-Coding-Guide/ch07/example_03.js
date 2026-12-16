export function validateEnvScope(env) {
  const isProd = env.VERCEL_ENV === 'production';
  const isLiveStripe = (env.STRIPE_SECRET_KEY || '').startsWith('sk_live_');
  const isProdDb = (env.DATABASE_URL || '').includes('prod-db');
  if (!isProd && (isLiveStripe || isProdDb)) {
    throw new Error('ENV_SAFETY_ABORT: production credentials detected outside production!');
  }
  return { scope: env.VERCEL_ENV || 'development', safe: true };
}
