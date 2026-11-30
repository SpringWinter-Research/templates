import assert from 'node:assert/strict';
import {test} from 'node:test';
import {once} from 'node:events';
import {createServer} from './server.mjs';

test('liveness is independent of PostgreSQL; readiness fails safely', async () => {
  let healthy = false;
  const server = createServer({query: async () => {if (!healthy) throw new Error('private connection detail');}});
  server.listen(0, '127.0.0.1'); await once(server, 'listening');
  const base = `http://127.0.0.1:${server.address().port}`;
  try {
    assert.equal((await fetch(base + '/health')).status, 200);
    const failure = await fetch(base + '/ready');
    assert.equal(failure.status, 503);
    assert.equal(await failure.text(), '{"database":"unavailable"}');
    healthy = true; assert.equal((await fetch(base + '/ready')).status, 200);
    assert.equal((await fetch(base + '/missing')).status, 404);
  } finally {server.closeAllConnections(); await new Promise(resolve => server.close(resolve));}
});
