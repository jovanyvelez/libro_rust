const { test, expect } = require('@playwright/test');

test('la portada presenta las dos ediciones y evita la navegación circular', async ({ page }) => {
  await page.goto('/');
  await expect(page.locator('.trpl-cover h1')).toHaveText('El lenguaje de programación Rust');
  await expect(page.locator('.trpl-edition-classic')).toContainText('Edición clásica');
  await expect(page.locator('.trpl-edition-interactive')).toContainText('Edición interactiva');
  await expect(page.locator('.trpl-edition')).toHaveCount(2);

  const classic = page.getByRole('link', { name: 'Leer el libro' });
  const interactive = page.getByRole('link', { name: 'Comenzar a aprender' });
  await expect(classic).toHaveAttribute('href', 'clasico/');
  await expect(interactive).toHaveAttribute('href', 'ch01-00-getting-started.html');
  expect(await interactive.getAttribute('href')).not.toMatch(/^(?:\.\/)?(?:index\.html)?$/);

  await interactive.click();
  await expect(page).toHaveURL(/\/ch01-00-getting-started\.html$/);
  await expect(page.locator('.interactive-only')).toHaveCount(0);
  await expect(page.locator('#trpl-interactive-toggle')).toHaveCount(0);
});

test('el botón clásico lleva a la portada clásica sin capa interactiva', async ({ page }) => {
  await page.goto('/');
  await page.getByRole('link', { name: 'Leer el libro' }).click();
  await expect(page).toHaveURL(/\/clasico\/$/);
  await expect(page.locator('main h1').first()).toContainText('El lenguaje de programación Rust');
  await expect(page.locator('.interactive-only')).toHaveCount(0);
  await expect(page.locator('#trpl-interactive-toggle')).toHaveCount(0);
});

test('la portada apila las tarjetas en móvil y no desborda', async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto('/');
  const classic = await page.locator('.trpl-edition-classic').boundingBox();
  const interactive = await page.locator('.trpl-edition-interactive').boundingBox();
  expect(interactive.y).toBeGreaterThan(classic.y + classic.height - 1);
  const overflow = await page.evaluate(
    () => document.documentElement.scrollWidth - document.documentElement.clientWidth,
  );
  expect(overflow).toBeLessThanOrEqual(1);
});

test('la portada se puede usar con teclado', async ({ page }) => {
  await page.goto('/');
  const interactive = page.getByRole('link', { name: 'Comenzar a aprender' });
  await interactive.focus();
  await page.keyboard.press('Enter');
  await expect(page).toHaveURL(/\/ch01-00-getting-started\.html$/);
});

test('los metadatos distinguen las dos ediciones y declaran canónicos propios', async ({ page }) => {
  await page.goto('/');
  await expect(page).toHaveTitle(/Edición comunitaria en español/);
  await expect(page.locator('meta[name="description"]')).toHaveAttribute('content', /edición clásica/i);
  await expect(page.locator('link[rel="canonical"]')).toHaveAttribute(
    'href',
    'https://jovanyvelez.github.io/libro_rust/',
  );
  await expect(page.locator('meta[property="og:image"]')).toHaveAttribute(
    'content',
    'https://jovanyvelez.github.io/libro_rust/og-cover.png',
  );

  await page.goto('/ch04-01-what-is-ownership.html');
  await expect(page).toHaveTitle(/Edición interactiva/);
  await expect(page.locator('link[rel="canonical"]')).toHaveAttribute(
    'href',
    'https://jovanyvelez.github.io/libro_rust/ch04-01-what-is-ownership.html',
  );
  await expect(page.locator('link[rel="alternate"]')).toHaveAttribute(
    'href',
    'https://jovanyvelez.github.io/libro_rust/clasico/ch04-01-what-is-ownership.html',
  );

  await page.goto('/clasico/ch04-01-what-is-ownership.html');
  await expect(page).toHaveTitle(/Edición clásica/);
  await expect(page.locator('link[rel="canonical"]')).toHaveAttribute(
    'href',
    'https://jovanyvelez.github.io/libro_rust/clasico/ch04-01-what-is-ownership.html',
  );
  await expect(page.locator('link[rel="alternate"]')).toHaveAttribute(
    'href',
    'https://jovanyvelez.github.io/libro_rust/ch04-01-what-is-ownership.html',
  );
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

test('los avisos del capítulo 1 solo aparecen en la edición interactiva', async ({ page }) => {
  await page.goto('/ch01-02-hello-world.html');
  await page.evaluate(() => localStorage.clear());
  await page.reload();
  const notice = page.locator('.trpl-notice');
  await expect(notice).toHaveCount(1);
  await expect(notice).toBeHidden();
  await page.locator('#trpl-interactive-toggle').click();
  await expect(notice).toBeVisible();
  await expect(notice.getByRole('link', { name: /De los lenguajes interpretados a Rust/ })).toHaveAttribute(
    'href',
    'como-funciona-la-compilacion.html',
  );

  await page.goto('/clasico/ch01-02-hello-world.html');
  await expect(page.locator('.trpl-notice')).toHaveCount(0);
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
    expect(html).not.toMatch(/data-chapter-id=|data-quiz-id=|trpl-interactive:start|trpl-cover:start|trpl-notice/);
    expect(html).not.toMatch(/theme\/interactive(?:-[a-f0-9]+)?\.(js|css)/);
  }
});
