import pg from 'pg';
import {readiness} from '../../../lib/readiness.mjs';
export const dynamic = 'force-dynamic';
let pool;
export async function GET() {
  if (!process.env.DATABASE_URL) return Response.json({database: 'unconfigured'}, {status: 503});
  pool ??= new pg.Pool({connectionString: process.env.DATABASE_URL, connectionTimeoutMillis: 5000})
    .on('error', () => console.error('PostgreSQL connection failed'));
  return readiness(pool);
}
