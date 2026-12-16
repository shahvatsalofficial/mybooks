export function assertPoolConfig(databaseUrl: string, isProd: boolean) {
  const url = new URL(databaseUrl);
  if (isProd && url.searchParams.get('pgbouncer') !== 'true') {
    throw new Error('Production DATABASE_URL must include ?pgbouncer=true');
  }
  const limit = Number(url.searchParams.get('connection_limit') ?? '0');
  if (isProd && (limit < 1 || limit > 15)) {
    throw new Error('Set connection_limit between 1 and 15 per serverless worker');
  }
}
