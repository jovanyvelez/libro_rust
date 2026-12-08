const { test, expect } = require('@playwright/test');

test('las páginas ajenas al piloto no cargan recursos ni escriben progreso interactivo', async ({ page }) => {
  const resources = [];
  page.on('request', request => resources.push(request.url()));
  await page.goto('/ch01-00-getting-started.html');
  await expect(page.locator('.interactive-only')).toHaveCount(0);
  await expect(page.locator('#trpl-interactive-toggle')).toHaveCount(0);
  expect(resources.filter(url => /interactive(?:-[a-f0-9]+)?\.(js|css)/.test(url))).toEqual([]);
  expect(await page.evaluate(() => localStorage.getItem('trpl-es-progress-v1'))).toBeNull();
});

test('la edición clásica se sirve en /clasico/ sin capa interactiva', async ({ page }) => {
  const resources = [];
  page.on('request', request => resources.push(request.url()));
  await page.goto('/clasico/ch04-01-what-is-ownership.html');
  await expect(page.locator('.interactive-only')).toHaveCount(0);
  await expect(page.locator('#trpl-interactive-toggle')).toHaveCount(0);
  await expect(page).toHaveTitle(/¿Qué es la propiedad\?/);
  expect(resources.filter(url => /interactive(?:-[a-f0-9]+)?\.(js|css)/.test(url))).toEqual([]);
});

test('la variante estrictamente clásica no contiene suplementos ni recursos interactivos', async ({ page }) => {
  const resources = [];
  page.on('request', request => resources.push(request.url()));
  await page.goto('http://127.0.0.1:18767/ch04-01-what-is-ownership.html');
  await expect(page.locator('.interactive-only')).toHaveCount(0);
  await expect(page.locator('#trpl-interactive-toggle')).toHaveCount(0);
  expect(resources.filter(url => /interactive(?:-[a-f0-9]+)?\.(js|css)/.test(url))).toEqual([]);
  expect(await page.evaluate(() => localStorage.getItem('trpl-es-progress-v1'))).toBeNull();
});

test('la salida de impresión no contiene suplementos ni recursos interactivos', async ({ request }) => {
  for (const root of ['http://127.0.0.1:18766', 'http://127.0.0.1:18767']) {
    const response = await request.get(`${root}/print.html`);
    expect(response.ok()).toBeTruthy();
    const html = await response.text();
    expect(html).not.toMatch(/data-chapter-id=|data-quiz-id=|trpl-interactive:start/);
    expect(html).not.toMatch(/theme\/interactive(?:-[a-f0-9]+)?\.(js|css)/);
  }
});
