import { chromium } from 'playwright';

export async function scrapePlan(url, userAgent) {
  const browser = await chromium.launch({ headless: true });
  try {
    const context = await browser.newContext({ userAgent });
    const page = await context.newPage();
    await page.goto(url, { waitUntil: 'networkidle', timeout: 15000 });
    const cards = await page.locator('[data-testid="pricing-card"]').all();
    const rows = [];
    for (const card of cards) {
      const plan = (await card.getByRole('heading').innerText()).trim();
      const price = (await card.locator('[data-testid="plan-price"]').innerText()).trim();
      rows.push({ url, plan, price, capturedAt: new Date().toISOString() });
    }
    return rows;
  } finally {
    await browser.close();
  }
}
