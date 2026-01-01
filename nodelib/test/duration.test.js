import assert from 'node:assert/strict';
import { test } from 'node:test';

import { formatDuration } from '../src/duration.js';

test('formats hours, minutes and seconds', () => {
  assert.equal(formatDuration(3725), '1h 2m 5s');
  assert.equal(formatDuration(60), '1m');
  assert.equal(formatDuration(0), '0s');
});

test('rejects negative and fractional input', () => {
  assert.throws(() => formatDuration(-1), RangeError);
  assert.throws(() => formatDuration(1.5), RangeError);
});

test('parses what formatDuration prints', async () => {
  const { parseDuration } = await import('../src/duration.js');
  assert.equal(parseDuration('1h 2m 5s'), 3725);
  assert.equal(parseDuration('90s'), 90);
  for (const seconds of [0, 59, 60, 3600, 86399]) {
    assert.equal(parseDuration(formatDuration(seconds)), seconds);
  }
  assert.throws(() => parseDuration('soon'), SyntaxError);
  assert.throws(() => parseDuration(''), SyntaxError);
});
