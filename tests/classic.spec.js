const { test, expect } = require('@playwright/test');

test.use({ javaScriptEnabled: false });

test('sin JavaScript se conserva la edición clásica y la capa interactiva queda oculta', async ({ page }) => {
  await page.goto('/ch04-01-what-is-ownership.html');
  await expect(page.locator('main h2').first()).toContainText('¿Qué es la propiedad?');
  await expect(page.locator('.interactive-only').first()).toBeHidden();
  await expect(page.locator('#trpl-interactive-toggle')).toHaveCount(0);
  await expect(page.locator('#trpl-progress-panel')).toHaveCount(0);
});
