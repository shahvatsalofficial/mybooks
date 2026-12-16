const start = Date.now();
const res = await fetch(process.env.HEALTH_URL);
const ms = Date.now() - start;
if (res.status !== 200 || ms > 800) {
  console.error(`SMOKE_FAIL status=${res.status} latency=${ms}ms`);
  process.exit(1);
}
console.log(`SMOKE_OK status=200 latency=${ms}ms`);
