import { Decimal } from '@prisma/client/runtime/library';
import { withTenantDb } from './tenant-client';

export async function recordUsageIdempotent(input: {
  tenantId: string;
  idempotencyKey: string;
  tokensIn: number;
  tokensOut: number;
  costUsd: string;
}) {
  return withTenantDb(input.tenantId, async (tx) => {
    const res = await tx.usageEvent.createMany({
      data: [{
        tenantId: input.tenantId,
        idempotencyKey: input.idempotencyKey,
        tokensIn: input.tokensIn,
        tokensOut: input.tokensOut,
        costUsd: new Decimal(input.costUsd),
      }],
      skipDuplicates: true,
    });
    return { inserted: res.count === 1 };
  });
}
