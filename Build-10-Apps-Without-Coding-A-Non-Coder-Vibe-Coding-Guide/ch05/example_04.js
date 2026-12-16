export async function appendDigestRows(sheetsClient, spreadsheetId, rows) {
  if (rows.length === 0) return { updatedRows: 0 };
  if (rows.length > 50) {
    throw new Error(`CIRCUIT_BREAKER_TRIPPED: refused to append ${rows.length} rows`);
  }
  const values = rows.map((r) => [
    r.capturedAt,
    new URL(r.url).hostname,
    r.plan,
    (r.priceCents / 100).toFixed(2),
    r.hash,
    r.url,
  ]);
  const res = await sheetsClient.spreadsheets.values.append({
    spreadsheetId,
    range: 'Digest!A:F',
    valueInputOption: 'USER_ENTERED',
    requestBody: { values },
  });
  return { updatedRows: res.data.updates.updatedRows };
}
