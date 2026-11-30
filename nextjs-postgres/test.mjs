import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readiness} from './lib/readiness.mjs';
import {GET} from './app/api/health/route.js';
test('health and database readiness never expose connection details', async () => {
  assert.equal(GET().status, 200);
  assert.equal((await readiness({query: async () => {}})).status, 200);
  const failure = await readiness({query: async () => {throw Error('secret');}});
  assert.equal(failure.status, 503);
  assert.deepEqual(await failure.json(), {database: 'unavailable'});
});


test('idle database disconnects are handled without leaking credentials', async () => {
  const {EventEmitter} = await import('node:events');
  const {default: pg} = await import('pg');
  const {GET: ready} = await import('./app/api/ready/route.js');
  const previousPool = pg.Pool;
  const previousUrl = process.env.DATABASE_URL;
  const previousError = console.error;
  let pool;
  const logs = [];
  class FakePool extends EventEmitter {
    constructor() { super(); pool = this; }
    async query() { throw Error('private connection details'); }
  }
  try {
    pg.Pool = FakePool;
    process.env.DATABASE_URL = 'test-only-placeholder';
    console.error = message => logs.push(message);
    assert.equal((await ready()).status, 503);
    assert.doesNotThrow(() => pool.emit('error', Error('postgres://private-credentials')));
    assert.deepEqual(logs, ['PostgreSQL connection failed']);
  } finally {
    pg.Pool = previousPool;
    console.error = previousError;
    if (previousUrl === undefined) delete process.env.DATABASE_URL;
    else process.env.DATABASE_URL = previousUrl;
  }
});
