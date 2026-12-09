const { test, expect } = require('@playwright/test');
const AxeBuilder = require('@axe-core/playwright').default;

test.describe('accesibilidad de la capa interactiva', () => {
  test('el piloto activo no presenta violaciones detectables por axe', async ({ page }) => {
    await page.goto('/ch04-01-what-is-ownership.html');
    await page.evaluate(() => localStorage.clear());
    await page.reload();
    await page.locator('#trpl-interactive-toggle').click();

    const results = await new AxeBuilder({ page })
      .include('.interactive-only')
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

    await expect(page.locator('.trpl-quiz fieldset legend')).toHaveCount(6);
    await expect(page.locator('.trpl-quiz .trpl-quiz-feedback[role="status"]')).toHaveCount(6);
    await expect(page.locator('.trpl-viz .trpl-viz-fallback')).toHaveCount(1);
    await expect(page.locator('.trpl-viz [data-viz-prev]')).toHaveAttribute('disabled', '');
  });

  test('se puede recorrer el diagrama en tema oscuro, con teclado y movimiento reducido', async ({ page }) => {
    await page.setViewportSize({ width: 390, height: 844 });
    await page.emulateMedia({ colorScheme: 'dark', reducedMotion: 'reduce' });
    await page.goto('/ch04-01-what-is-ownership.html?modo=interactivo#practica-propiedad');
    const diagram = page.locator('#practica-propiedad');
    await expect(diagram).toBeVisible();
    await diagram.getByRole('button', { name: 'Siguiente' }).press('Enter');
    await expect(diagram.getByText('Paso 2 de 3')).toBeVisible();
    const results = await new AxeBuilder({ page }).include('#practica-propiedad')
      .withTags(['wcag2a', 'wcag2aa', 'wcag21aa']).analyze();
    expect(results.violations).toEqual([]);
    expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(391);
  });
});

test('la portada y el selector de edición pasan axe en tema claro y oscuro', async ({ page }) => {
  for (const scheme of ['light', 'dark']) {
    await page.emulateMedia({ colorScheme: scheme });
    await page.goto('/');
    const results = await new AxeBuilder({ page })
      .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'])
      .analyze();
    expect(results.violations, `violaciones en portada (${scheme})`).toEqual([]);
  }
});

test('las páginas con actividades pasan axe con el modo activo', async ({ page }) => {
  test.setTimeout(90_000);
  const pages = [
    '/como-funciona-la-compilacion.html',
    '/ch03-01-variables-and-mutability.html',
    '/ch03-02-data-types.html',
    '/ch03-03-how-functions-work.html',
    '/ch03-05-control-flow.html',
    '/ch04-00-understanding-ownership.html',
    '/ch04-01-what-is-ownership.html',
    '/ch04-02-references-and-borrowing.html',
    '/ch04-03-slices.html',
    '/ch10-03-lifetime-syntax.html',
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
