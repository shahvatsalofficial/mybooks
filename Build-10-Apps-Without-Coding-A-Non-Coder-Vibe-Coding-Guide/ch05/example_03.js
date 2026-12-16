import crypto from 'node:crypto';

export function normalizeRecord(raw) {
  const cleaned = raw.price.replace(/(\d),(\d{2})\b/g, '$1.$2').replace(/[^0-9.]/g, '');
  const priceCents = Math.round(Number(cleaned) * 100);
  const slug = raw.plan.toLowerCase().replace(/[^a-z0-9]+/g, '-');
  const cycle = raw.billingCycle || 'monthly';
  const key = `${new URL(raw.url).hostname}|${slug}|${cycle}|${priceCents}`;
  const hash = crypto.createHash('sha256').update(key).digest('hex').slice(0, 16);
  return { ...raw, slug, billingCycle: cycle, priceCents, hash };
}
