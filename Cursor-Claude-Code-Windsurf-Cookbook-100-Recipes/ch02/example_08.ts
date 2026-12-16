import { createHmac, randomBytes, timingSafeEqual } from 'node:crypto';

export function generateApiKey(pepper: string) {
  const rawSecret = randomBytes(24).toString('base64url');
  const plaintext = `pl_live_${rawSecret}`;
  const prefix = plaintext.slice(0, 14);
  const hash = createHmac('sha256', pepper).update(plaintext).digest('hex');
  return { plaintext, prefix, hash };
}

export function verifyApiKeyHash(candidate: string, storedHex: string, pepper: string): boolean {
  const actual = createHmac('sha256', pepper).update(candidate).digest();
  const expected = Buffer.from(storedHex, 'hex');
  return actual.length === expected.length && timingSafeEqual(actual, expected);
}
