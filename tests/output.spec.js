const { test, expect } = require('@playwright/test');

test('la portada lleva a la actividad situada entre las explicaciones clásicas', async ({ page }) => {
  await page.goto('/');
  const localBeforeExternal = await page.evaluate(() => {
    const local = document.querySelector('aside[aria-label="Recursos de aprendizaje de la edición en español"]');
    const external = Array.from(document.querySelectorAll('a')).find(link => link.href.includes('rust-book.cs.brown.edu'));
    return Boolean(local && external && (local.compareDocumentPosition(external) & Node.DOCUMENT_POSITION_FOLLOWING));
  });
  expect(localBeforeExternal).toBe(true);
  await page.getByRole('link', { name: 'Prueba la propiedad con actividades' }).click();
  await expect(page).toHaveURL(/ch04-01-what-is-ownership\.html#practica-propiedad$/);
  await expect(page.locator('#trpl-interactive-toggle')).toHaveAttribute('aria-pressed', 'true');
  await expect(page.locator('#practica-propiedad')).toBeInViewport();
  await expect(page.locator('#variables-and-data-interacting-with-move ~ .interactive-only + #scope-and-assignment')).toHaveCount(1);
  const exercise = page.locator('details').filter({ has: page.getByText('Aplica lo aprendido: conserva dos cadenas independientes', { exact: true }) }).first();
  const answer = exercise.getByText('Solución explicada', { exact: true });
  await expect(answer).toBeHidden();
  await exercise.locator(':scope > summary').press('Enter');
  await expect(answer).toBeVisible();
  await expect(exercise.getByText('El clon conserva el texto inicial', { exact: false })).toBeHidden();
  await answer.press('Enter');
  await expect(exercise.getByText('El clon conserva el texto inicial', { exact: false })).toBeVisible();
});

test('las fichas de diagnóstico tienen títulos editoriales y mensajes originales', async ({ page }) => {
  await page.goto('/acerca-de-esta-edicion.html#diagnosticos-rust');
  await expect(page.locator('#diagnostico-e0382')).toHaveText('E0382: valor usado después de moverlo');
  await expect(page.locator('#diagnostico-e0382 + p code')).toContainText('error[E0382]: borrow of moved value: `s`');
  await expect(page.locator('#diagnostico-e0106')).toHaveText('E0106: falta especificar un tiempo de vida');
});

test('se puede consultar el glosario desde la búsqueda en ambos idiomas', async ({ page }) => {
  await page.goto('/');
  await page.locator('#mdbook-search-toggle').click();
  await expect(page.locator('#mdbook-searchbar-outer')).not.toHaveClass(/searching/);
  const search = page.locator('#mdbook-searchbar');
  for (const term of ['ownership', 'propiedad']) {
    await search.fill(term);
    await search.press('End');
    await expect(page.locator('#mdbook-searchresults')).toContainText(/glosario/i);
  }
});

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
