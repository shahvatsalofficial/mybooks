// tests/e2e/checkout.spec.ts
import { test, expect } from "@playwright/test";

test("completes order with deterministic payment stub", async ({ page }) => {
  await page.route("**/api/v1/payments/intent", async (route) => {
    await route.fulfill({ status: 201, json: { id: "pi_test_901", status: "succeeded" } });
  });
  await page.goto("/checkout");
  await page.getByLabel("Billing Email").fill("ops@vibeflow.dev");
  const submitBtn = page.getByRole("button", { name: "Pay $49.00" });
  const responsePromise = page.waitForResponse("**/api/v1/payments/intent");
  await submitBtn.click();
  await responsePromise;
  await expect(page.getByRole("heading", { name: "Order Confirmed" })).toBeVisible();
});
