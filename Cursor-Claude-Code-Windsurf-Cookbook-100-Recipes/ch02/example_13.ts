import { env } from '@/env';

export function isTrustedOrigin(req: Request): boolean {
  if (req.method === 'GET' || req.method === 'HEAD') return true;
  const origin = req.headers.get('origin');
  if (!origin) return false;
  return origin === new URL(env.NEXT_PUBLIC_APP_URL).origin;
}
