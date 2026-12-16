import { withTenantDb } from './tenant-client';

export async function listUsageEventsPage(
  tenantId: string,
  cursorId?: string,
  limit = 25
) {
  return withTenantDb(tenantId, (tx) =>
    tx.usageEvent.findMany({
      where: { tenantId },
      take: limit + 1,
      ...(cursorId ? { cursor: { id: cursorId }, skip: 1 } : {}),
      orderBy: [{ createdAt: 'desc' }, { id: 'desc' }],
    })
  );
}
