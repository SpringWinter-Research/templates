import http from 'node:http';
import { pathToFileURL } from 'node:url';
import pg from 'pg';

export function createServer(pool) {
  return http.createServer(async (request, response) => {
    response.setHeader('Content-Type', 'application/json');
    if (request.url === '/health') return response.end(JSON.stringify({status: 'ok'}));
    if (request.url === '/ready') {
      try { await pool.query('SELECT 1'); return response.end(JSON.stringify({database: 'ready'})); }
      catch { response.statusCode = 503; return response.end(JSON.stringify({database: 'unavailable'})); }
    }
    if (request.url === '/') return response.end(JSON.stringify({message: 'Hello from Node.js'}));
    response.statusCode = 404;
    response.end(JSON.stringify({error: 'not_found'}));
  });
}

if (import.meta.url === pathToFileURL(process.argv[1]).href) {
  if (!process.env.DATABASE_URL) throw new Error('Set DATABASE_URL locally before starting.');
  const pool = new pg.Pool({connectionString: process.env.DATABASE_URL, connectionTimeoutMillis: 5000});
  pool.on('error', () => console.error('PostgreSQL connection failed'));
  const server = createServer(pool).listen(Number(process.env.PORT || 3000), '0.0.0.0');
  for (const signal of ['SIGINT', 'SIGTERM']) process.on(signal, () => server.close(() => pool.end().then(() => process.exit(0))));
}
