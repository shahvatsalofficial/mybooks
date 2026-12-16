import dns from 'node:dns/promises';

export async function verifyZone(domain) {
  const aRecords = await dns.resolve4(domain);
  const cnameRecords = await dns.resolveCname(`www.${domain}`);
  const txtRecords = (await dns.resolveTxt(domain)).flat();
  const hasSpf = txtRecords.some((t) => t.startsWith('v=spf1'));
  if (!aRecords.includes('76.76.21.21')) throw new Error(`BAD_APEX_A: ${aRecords}`);
  if (!cnameRecords.includes('cname.vercel-dns.com')) throw new Error(`BAD_WWW_CNAME: ${cnameRecords}`);
  if (!hasSpf) throw new Error('MISSING_SPF_TXT');
  return { domain, aRecords, cnameRecords, hasSpf };
}
