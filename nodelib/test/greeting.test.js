import assert from 'node:assert/strict';
import { test } from 'node:test';

import { DEFAULT_GREETING, greet } from '../src/greeting.js';

test('greets with the default greeting', () => {
  assert.equal(DEFAULT_GREETING, 'Hi');
  assert.equal(greet('Ada'), 'Hi, Ada!');
});

test('accepts a custom greeting', () => {
  assert.equal(greet('Ada', 'Welcome'), 'Welcome, Ada!');
});

test('falls back to stranger for a blank name', () => {
  assert.equal(greet('   ', 'Welcome'), 'Welcome, stranger!');
});
