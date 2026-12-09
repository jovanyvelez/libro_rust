const { test, expect } = require('@playwright/test');

const PILOT = [
  { path: '/como-funciona-la-compilacion.html', quizzes: 9, visualizations: 2 },
  { path: '/ch03-01-variables-and-mutability.html', quizzes: 7, visualizations: 0 },
  { path: '/ch03-02-data-types.html', quizzes: 5, visualizations: 0 },
  { path: '/ch03-03-how-functions-work.html', quizzes: 4, visualizations: 0 },
  { path: '/ch03-05-control-flow.html', quizzes: 4, visualizations: 0 },
  { path: '/ch04-00-understanding-ownership.html', quizzes: 0, visualizations: 0 },
  { path: '/ch04-01-what-is-ownership.html', quizzes: 6, visualizations: 1 },
  { path: '/ch04-02-references-and-borrowing.html', quizzes: 3, visualizations: 1 },
  { path: '/ch04-03-slices.html', quizzes: 4, visualizations: 1 },
  { path: '/ch10-03-lifetime-syntax.html', quizzes: 5, visualizations: 0 },
];

for (const unit of PILOT) {
  test(`el piloto ${unit.path} se activa sin peticiones externas`, async ({ page }) => {
    const external = [];
    const errors = [];
    page.on('request', request => {
      const url = new URL(request.url());
      const knownBaseSiteService = url.hostname === 'play.rust-lang.org';
      if (url.hostname !== '127.0.0.1' && url.hostname !== 'localhost' && !knownBaseSiteService) external.push(request.url());
    });
    page.on('pageerror', error => errors.push(String(error)));

    await page.goto(unit.path);
    await page.evaluate(() => localStorage.clear());
    await page.reload();
    await page.locator('#trpl-interactive-toggle').click();

    await expect(page.locator('.interactive-only').first()).toBeVisible();
    await expect(page.locator('.trpl-quiz')).toHaveCount(unit.quizzes);
    await expect(page.locator('.trpl-viz')).toHaveCount(unit.visualizations);
    expect(external, 'la capa no debe cargar recursos externos').toEqual([]);
    expect(errors, 'no debe haber errores JavaScript').toEqual([]);
  });
}
