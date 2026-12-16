import { z } from 'zod';
import { auth } from '@/auth';

export type ActionResult<T> =
  | { ok: true; data: T }
  | { ok: false; code: 'UNAUTHORIZED' | 'VALIDATION_ERROR'; message: string };

export function createSafeAction<TInput extends z.ZodTypeAny, TOut>(
  schema: TInput,
  fn: (input: z.infer<TInput>, ctx: { tenantId: string; userId: string }) => Promise<TOut>
) {
  return async (raw: unknown): Promise<ActionResult<TOut>> => {
    const session = await auth();
    if (!session?.user?.tenantId) {
      return { ok: false, code: 'UNAUTHORIZED', message: 'Sign in required.' };
    }
    const parsed = schema.safeParse(raw);
    if (!parsed.success) {
      return { ok: false, code: 'VALIDATION_ERROR', message: parsed.error.issues[0]?.message ?? 'Invalid input' };
    }
    const data = await fn(parsed.data, { tenantId: session.user.tenantId, userId: session.user.id });
    return { ok: true, data };
  };
}
