if (cards.length < 2) {
  await page.screenshot({ path: 'tmp/drift.png', fullPage: true });
  throw new Error(`SCHEMA_DRIFT_ERROR: expected >=2 cards, got ${cards.length}`);
}
