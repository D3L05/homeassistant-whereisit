import test from 'node:test';
import assert from 'node:assert/strict';
import { deepLinkPath } from './ha-deep-link.js';

test('accepts box and unit paths only', () => {
  assert.equal(deepLinkPath('/box/00000000-0000-4000-8000-000000000001'), '/box/00000000-0000-4000-8000-000000000001');
  assert.equal(deepLinkPath('/unit/3/'), '/unit/3');
  for (const p of ['', undefined, '/', '/settings', '/box/', '/box/a/b', '/box/../x', '//evil.com/box/1']) {
    assert.equal(deepLinkPath(p), null);
  }
});
