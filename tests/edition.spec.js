const { test, expect } = require('@playwright/test');

test('el selector conserva el capítulo y el ancla entre ediciones', async ({ page }) => {
  await page.goto('/ch04-01-what-is-ownership.html#variables-and-data-interacting-with-move');
  const classicLink = page.locator('.trpl-edition-switcher [data-edition-link="classic"]');
  await expect(classicLink).toHaveAttribute(
    'href',
    'clasico/ch04-01-what-is-ownership.html#variables-and-data-interacting-with-move',
  );
  await classicLink.click();
  await expect(page).toHaveURL(
    /\/clasico\/ch04-01-what-is-ownership\.html#variables-and-data-interacting-with-move$/,
  );
  await expect(page.locator('html')).toHaveAttribute('data-trpl-edition', 'classic');
  await expect(page.locator('.interactive-only')).toHaveCount(0);

  const interactiveLink = page.locator('.trpl-edition-switcher [data-edition-link="interactive"]');
  await expect(interactiveLink).toHaveAttribute(
    'href',
    '../ch04-01-what-is-ownership.html#variables-and-data-interacting-with-move',
  );
  await interactiveLink.click();
  await expect(page).toHaveURL(
    /\/ch04-01-what-is-ownership\.html#variables-and-data-interacting-with-move$/,
  );
  await expect(page.locator('html')).toHaveAttribute('data-trpl-edition', 'interactive');
  await expect(page.locator('#trpl-interactive-toggle')).toBeVisible();
});

test('el selector usa una alternativa razonable cuando no hay página equivalente', async ({ page }) => {
  await page.goto('/');
  const classic = page.locator('.trpl-edition-switcher [data-edition-link="classic"]');
  await expect(classic).toHaveAttribute('href', 'clasico/index.html');
  await classic.click();
  await expect(page).toHaveURL(/\/clasico\/index\.html$/);
  await expect(page.locator('main h1').first()).toContainText('El lenguaje de programación Rust');

  const interactive = page.locator('.trpl-edition-switcher [data-edition-link="interactive"]');
  await expect(interactive).toHaveAttribute('href', '../index.html');
  await interactive.click();
  await expect(page).toHaveURL(/\/index\.html$/);
  await expect(page.locator('.trpl-cover')).toBeVisible();
});

test('cambiar de edición no borra el progreso local', async ({ page }) => {
  await page.goto('/ch04-01-what-is-ownership.html');
  await page.evaluate(() => {
    localStorage.setItem('trpl-es-progress-v1', JSON.stringify({
      version: 1,
      completedChapters: { 'ch04-01': true },
      quizzes: {},
      lastPath: '/ch04-01-what-is-ownership.html',
      lastTitle: '¿Qué es la propiedad?',
    }));
  });
  await page.locator('.trpl-edition-switcher [data-edition-link="classic"]').click();
  await expect(page).toHaveURL(/\/clasico\/ch04-01-what-is-ownership\.html$/);
  const progress = await page.evaluate(() => localStorage.getItem('trpl-es-progress-v1'));
  expect(JSON.parse(progress).completedChapters['ch04-01']).toBe(true);
});

test('el selector marca la edición actual y no genera bucles en la portada clásica', async ({ page }) => {
  await page.goto('/clasico/index.html');
  await expect(page.locator('.trpl-edition-switcher [data-edition-link="classic"]')).toHaveAttribute(
    'aria-current',
    'page',
  );
  await expect(page.locator('.trpl-edition-switcher [data-edition-link="interactive"]')).not.toHaveAttribute(
    'aria-current',
    'page',
  );
  await expect(page.locator('.trpl-cover')).toHaveCount(0);
});
