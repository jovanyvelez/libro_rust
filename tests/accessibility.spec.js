const { test, expect } = require('@playwright/test');
const AxeBuilder = require('@axe-core/playwright').default;

test.describe('accesibilidad de la capa interactiva', () => {
  test('el piloto activo no presenta violaciones detectables por axe', async ({ page }) => {
    await page.goto('/ch04-01-what-is-ownership.html');
    await page.evaluate(() => localStorage.clear());
    await page.reload();
    await page.locator('#trpl-interactive-toggle').click();

    const results = await new AxeBuilder({ page })
      .include('.trpl-layer')
      .include('#trpl-progress-panel')
      .include('#trpl-interactive-toggle')
      .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'])
      .analyze();

    if (results.violations.length > 0) {
      for (const violation of results.violations) {
        console.log(`[axe] ${violation.id}: ${violation.help}`);
        for (const node of violation.nodes) {
          console.log(`  ${node.target.join(' ')}`);
        }
      }
    }
    expect(results.violations).toEqual([]);
  });

  test('las actividades tienen estructura accesible y texto alternativo', async ({ page }) => {
    await page.goto('/ch04-01-what-is-ownership.html');
    await page.evaluate(() => localStorage.clear());
    await page.reload();
    await page.locator('#trpl-interactive-toggle').click();

    await expect(page.locator('.trpl-quiz fieldset legend')).toHaveCount(3);
    await expect(page.locator('.trpl-quiz .trpl-quiz-feedback[role="status"]')).toHaveCount(3);
    await expect(page.locator('.trpl-viz .trpl-viz-fallback')).toHaveCount(1);
    await expect(page.locator('.trpl-viz [data-viz-prev]')).toHaveAttribute('disabled', '');
  });
});

test('las cuatro páginas del piloto pasan axe con el modo activo', async ({ page }) => {
  const pages = [
    '/ch04-00-understanding-ownership.html',
    '/ch04-01-what-is-ownership.html',
    '/ch04-02-references-and-borrowing.html',
    '/ch04-03-slices.html',
  ];
  for (const path of pages) {
    await page.goto(path);
    await page.evaluate(() => localStorage.clear());
    await page.reload();
    await page.locator('#trpl-interactive-toggle').click();
    const results = await new AxeBuilder({ page })
      .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'])
      .analyze();
    expect(results.violations, `violaciones en ${path}`).toEqual([]);
  }
});
