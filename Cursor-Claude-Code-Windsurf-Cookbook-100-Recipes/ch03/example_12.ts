import { PrismaClient } from '@prisma/client';

const prisma = new PrismaClient();
const TENANTS = [
  { id: '11111111-1111-4111-8111-111111111111', slug: 'acme-ai' },
  { id: '22222222-2222-4222-8222-222222222222', slug: 'zenith-labs' },
];

for (const t of TENANTS) {
  await prisma.tenant.upsert({ where: { id: t.id }, update: {}, create: t });
}
console.log('Seeded', TENANTS.length, 'tenants.');
await prisma.$disconnect();
