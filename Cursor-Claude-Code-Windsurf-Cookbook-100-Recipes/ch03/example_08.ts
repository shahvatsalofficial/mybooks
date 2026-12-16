import { withTenantDb } from './tenant-client';

export async function findCachedResponse(tenantId: string, embedding: number[]) {
  const vec = `[${embedding.join(',')}]`;
  return withTenantDb(tenantId, async (tx) => {
    await tx.$executeRaw`SET LOCAL hnsw.iterative_scan = strict_order`;
    const rows = await tx.$queryRaw<Array<{ responseText: string; distance: number }>>`
      SELECT "responseText", ("embedding" <=> ${vec}::vector) AS distance
      FROM "PromptCache"
      WHERE "tenantId" = ${tenantId}::uuid
        AND ("embedding" <=> ${vec}::vector) < 0.08
      ORDER BY "embedding" <=> ${vec}::vector
      LIMIT 1
    `;
    return rows[0] ?? null;
  });
}
