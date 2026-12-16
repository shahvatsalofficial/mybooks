import { PrismaClient } from '@prisma/client';

const prisma = new PrismaClient();
const plan = await prisma.$queryRawUnsafe(`
  EXPLAIN (FORMAT JSON)
  SELECT id, "costUsd" FROM "UsageEvent"
  WHERE "tenantId" = '11111111-1111-4111-8111-111111111111'::uuid
  ORDER BY "createdAt" DESC LIMIT 25
`);
const json = JSON.stringify(plan);
if (json.includes('"Seq Scan"') && !json.includes('Index')) {
  throw new Error('Regression: Sequential scan detected on UsageEvent');
}
console.log('[OK] Index scan verified for tenant usage timeline.');
await prisma.$disconnect();
