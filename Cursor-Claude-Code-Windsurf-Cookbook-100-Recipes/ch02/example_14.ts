import { prisma } from '@/lib/prisma';

export async function provisionTenant(userId: string, orgName: string, slug: string) {
  return prisma.$transaction(async (tx) => {
    const tenant = await tx.tenant.create({ data: { name: orgName, slug } });
    await tx.membership.create({ data: { userId, tenantId: tenant.id, role: 'OWNER' } });
    await tx.quotaPolicy.create({ data: { tenantId: tenant.id, monthlyTokenLimit: 1_000_000 } });
    return tenant;
  });
}
