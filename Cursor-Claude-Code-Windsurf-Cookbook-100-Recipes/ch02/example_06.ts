import { NextResponse } from 'next/server';
import { auth } from '@/auth';

type Role = 'OWNER' | 'ADMIN' | 'VIEWER';

export function withAuth(
  allowed: Role[],
  handler: (req: Request, ctx: { userId: string; tenantId: string; role: Role }) => Promise<Response>
) {
  return async (req: Request) => {
    const session = await auth();
    if (!session?.user?.id || session.user.tenantId === 'pending') {
      return NextResponse.json({ error: 'Unauthorized' }, { status: 401 });
    }
    if (!allowed.includes(session.user.role)) {
      return NextResponse.json({ error: 'Forbidden' }, { status: 403 });
    }
    return handler(req, {
      userId: session.user.id,
      tenantId: session.user.tenantId,
      role: session.user.role,
    });
  };
}
