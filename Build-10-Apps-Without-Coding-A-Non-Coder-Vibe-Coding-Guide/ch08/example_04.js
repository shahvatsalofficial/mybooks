import assert from 'node:assert/strict';
import { normalizeRecord } from '../app8/normalize.mjs';

const euroInput = { url: 'https://acme.test/pricing', plan: 'Pro', price: '€49,00' };
const result = normalizeRecord(euroInput);
assert.equal(result.priceCents, 4900);
console.log('PASS: European comma-decimal price normalized to 4900 cents');
