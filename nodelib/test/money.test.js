import assert from 'node:assert/strict';
import { test } from 'node:test';

import { formatCents, sumCents } from '../src/money.js';

test('formats whole and fractional amounts', () => {
  assert.equal(formatCents(1234), '12.34 EUR');
  assert.equal(formatCents(5), '0.05 EUR');
  assert.equal(formatCents(-250, 'USD'), '-2.50 USD');
});

test('rejects non-integer cents', () => {
  assert.throws(() => formatCents(1.5), TypeError);
});

test('sums a list of amounts', () => {
  assert.equal(sumCents([100, 250, -50]), 300);
  assert.equal(sumCents([]), 0);
});
