export async function readiness(pool) {
  try {await pool.query('SELECT 1'); return Response.json({database: 'ready'});}
  catch {return Response.json({database: 'unavailable'}, {status: 503});}
}
