import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

for (const vp of [{ width: 1440, height: 900 }, { width: 375, height: 812 }]) {
  test(`dashboard usage passes axe-core at ${vp.width}x${vp.height}`, async ({ page }) => {
    await page.setViewportSize(vp);
    await page.goto('/dashboard/usage');
    const results = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa']).analyze();
    const blocking = results.violations.filter((v) => v.impact === 'critical' || v.impact === 'serious');
    expect(blocking).toEqual([]);
  });
}
