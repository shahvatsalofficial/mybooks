export async function runDeployGate(baseUrl, requireHsts = true) {
  const start = Date.now();
  const res = await fetch(`${baseUrl}/api/health`);
  const latencyMs = Date.now() - start;
  const hsts = res.headers.get('strict-transport-security');
  if (res.status !== 200) throw new Error(`HEALTH_HTTP_${res.status}`);
  if (latencyMs > 800) throw new Error(`SLOW_HEALTH_${latencyMs}ms`);
  if (requireHsts && !hsts) throw new Error('MISSING_HSTS_HEADER');
  return { status: res.status, latencyMs, hsts: Boolean(hsts) };
}
