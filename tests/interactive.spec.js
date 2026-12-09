const { test, expect } = require('@playwright/test');
const { readFile } = require('node:fs/promises');
const manifest = require('../interactive/manifest.json');
const TOTAL_QUIZZES = manifest.pilot.quizzes.length;
const TOTAL_CHAPTERS = manifest.pilot.chapters.length;

const PILOT_PAGE = '/ch04-01-what-is-ownership.html';

async function clearAndOpen(page) {
  await page.goto(PILOT_PAGE);
  await page.evaluate(() => localStorage.clear());
  await page.reload();
}

test.describe('capa interactiva', () => {
  test('las preguntas de respuesta corta y de análisis de ejecución se evalúan', async ({ page }) => {
    await page.goto('/ch03-01-variables-and-mutability.html');
    await page.evaluate(() => localStorage.clear());
    await page.reload();
    await page.locator('#trpl-interactive-toggle').click();
    const shortQuiz = page.locator('.trpl-quiz[data-quiz-id="brown-ch03-01-mut"]');
    await shortQuiz.locator('.trpl-short-input').fill('mut');
    await shortQuiz.locator('.trpl-quiz-check').click();
    await expect(shortQuiz.locator('.trpl-quiz-feedback')).toContainText('Correcto');
    await expect(page.locator('#trpl-progress-quizzes')).toContainText(`1 de ${TOTAL_QUIZZES}`);

    await page.goto('/ch04-01-what-is-ownership.html');
    await expect(page.locator('#trpl-interactive-toggle')).toHaveAttribute('aria-pressed', 'true');
    const tracingQuiz = page.locator('.trpl-quiz[data-quiz-id="brown-ch04-01-move-tracing"]');
    await tracingQuiz.getByRole('radio', { name: 'Sí, compila.' }).check();
    await tracingQuiz.locator('.trpl-tracing-stdout').fill('hello world');
    await tracingQuiz.locator('.trpl-quiz-check').click();
    await expect(tracingQuiz.locator('.trpl-quiz-feedback')).toContainText('Correcto');
    await expect(page.locator('#trpl-progress-quizzes')).toContainText(`2 de ${TOTAL_QUIZZES}`);
  });

  test('una sesión nueva empieza sin progreso ni preferencias guardadas', async ({ browser }) => {
    const context = await browser.newContext({ baseURL: 'http://127.0.0.1:18766' });
    const page = await context.newPage();
    await page.goto(PILOT_PAGE);
    await expect(page.locator('#trpl-interactive-toggle')).toHaveAttribute('aria-pressed', 'false');
    await expect(page.locator('#trpl-progress-panel')).toBeHidden();
    await page.locator('#trpl-interactive-toggle').click();
    await expect(page.locator('#trpl-progress-chapters')).toContainText(`0 de ${TOTAL_CHAPTERS}`);
    await expect(page.locator('#trpl-progress-quizzes')).toContainText(`0 de ${TOTAL_QUIZZES}`);
    await expect(page.locator('.interactive-only').first()).toBeVisible();
    await context.close();
  });

  test('la edición clásica permanece oculta por defecto', async ({ page }) => {
    await clearAndOpen(page);
    await expect(page.locator('.interactive-only').first()).toBeHidden();
    await expect(page.locator('#trpl-progress-panel')).toBeHidden();
    await expect(page.locator('#trpl-interactive-toggle')).toBeVisible();
    await expect(page.locator('#trpl-interactive-toggle')).toHaveAttribute('aria-pressed', 'false');
  });

  test('el modo interactivo se activa, persiste y se puede desactivar', async ({ page }) => {
    await clearAndOpen(page);
    const toggle = page.locator('#trpl-interactive-toggle');
    await toggle.click();
    await expect(toggle).toHaveAttribute('aria-pressed', 'true');
    await expect(page.locator('.interactive-only').first()).toBeVisible();
    await expect(page.locator('#trpl-progress-panel')).toBeVisible();

    await page.reload();
    await expect(page.locator('.interactive-only').first()).toBeVisible();
    await expect(toggle).toHaveAttribute('aria-pressed', 'true');

    await toggle.click();
    await expect(page.locator('.interactive-only').first()).toBeHidden();
    await expect(toggle).toHaveAttribute('aria-pressed', 'false');
  });

  test('el toggle funciona con teclado', async ({ page }) => {
    await clearAndOpen(page);
    const toggle = page.locator('#trpl-interactive-toggle');
    await toggle.focus();
    await page.keyboard.press('Enter');
    await expect(toggle).toHaveAttribute('aria-pressed', 'true');
    await expect(page.locator('.interactive-only').first()).toBeVisible();
  });

  test('una respuesta correcta actualiza el progreso y persiste', async ({ page }) => {
    await clearAndOpen(page);
    await page.locator('#trpl-interactive-toggle').click();

    const quiz = page.locator('.trpl-quiz[data-quiz-id="ch04-01-stack-heap"]');
    await quiz.getByRole('radio', { name: 'En la pila están el puntero, la longitud y la capacidad; en el montículo están los bytes de «hola».', exact: true }).check();
    await quiz.locator('.trpl-quiz-check').click();

    await expect(quiz.locator('.trpl-quiz-feedback')).toContainText('Correcto');
    await expect(page.locator('#trpl-progress-quizzes')).toContainText(`1 de ${TOTAL_QUIZZES}`);
    await expect(quiz.locator('.trpl-quiz-history')).toBeVisible();
    expect(await quiz.locator('input[type="radio"]').evaluateAll(inputs => inputs.every(input => input.disabled))).toBe(true);
    await expect(quiz.locator('.trpl-quiz-retry')).toBeVisible();

    await page.reload();
    await expect(page.locator('.interactive-only').first()).toBeVisible();
    await expect(page.locator('.trpl-quiz[data-quiz-id="ch04-01-stack-heap"] .trpl-quiz-history')).toBeVisible();
    await expect(page.locator('#trpl-progress-quizzes')).toContainText(`1 de ${TOTAL_QUIZZES}`);
  });

  test('una respuesta incorrecta ofrece retroalimentación y permite reintentar', async ({ page }) => {
    await clearAndOpen(page);
    await page.locator('#trpl-interactive-toggle').click();

    const quiz = page.locator('.trpl-quiz[data-quiz-id="ch04-01-move"]');
    await quiz.getByRole('radio', { name: 'Compila y muestra «hola», porque s1 se copia.', exact: true }).check();
    await quiz.locator('.trpl-quiz-check').click();

    await expect(quiz.locator('.trpl-quiz-feedback')).toContainText('Aún no');
    await expect(quiz.locator('.trpl-quiz-feedback')).toContainText('La respuesta correcta es');
    await expect(quiz.locator('.trpl-quiz-feedback')).toContainText('movimiento');
    await expect(quiz.locator('.trpl-quiz-retry')).toBeVisible();
    expect(await quiz.locator('input[type="radio"]').evaluateAll(inputs => inputs.every(input => input.disabled))).toBe(true);
    await quiz.locator('.trpl-quiz-retry').click();
    await expect(quiz.locator('.trpl-quiz-feedback')).toBeHidden();
    await expect(quiz.locator('.trpl-quiz-check')).toBeEnabled();
    expect(await quiz.locator('input[type="radio"]').evaluateAll(inputs => inputs.every(input => !input.disabled))).toBe(true);
  });

  test('las visualizaciones avanzan y retroceden por pasos', async ({ page }) => {
    await clearAndOpen(page);
    await page.locator('#trpl-interactive-toggle').click();

    const viz = page.locator('.trpl-viz[data-viz-id="ch04-01-move"]');
    await expect(viz.locator('.trpl-viz-status')).toHaveText('Paso 1 de 3');
    await viz.locator('[data-viz-next]').click();
    await expect(viz.locator('.trpl-viz-status')).toHaveText('Paso 2 de 3');
    await expect(viz.locator('.trpl-viz-step[data-step="2"]')).toBeVisible();
    await viz.locator('[data-viz-prev]').click();
    await expect(viz.locator('.trpl-viz-status')).toHaveText('Paso 1 de 3');
  });

  test('marcar una sección como completada actualiza el panel y persiste', async ({ page }) => {
    await clearAndOpen(page);
    await page.locator('#trpl-interactive-toggle').click();
    const complete = page.locator('[data-complete-chapter="ch04-01"]');
    await complete.click();
    await expect(complete).toHaveAttribute('aria-pressed', 'true');
    await expect(page.locator('#trpl-progress-chapters')).toContainText(`1 de ${TOTAL_CHAPTERS}`);

    await page.reload();
    await expect(page.locator('#trpl-progress-chapters')).toContainText(`1 de ${TOTAL_CHAPTERS}`);
    await expect(page.locator('[data-complete-chapter="ch04-01"]')).toHaveAttribute('aria-pressed', 'true');
  });

  test('el progreso se puede exportar y restablecer', async ({ page }) => {
    await clearAndOpen(page);
    await page.locator('#trpl-interactive-toggle').click();
    await page.locator('[data-complete-chapter="ch04-01"]').click();
    const exported = page.waitForEvent('download');
    await page.locator('#trpl-progress-export').click();
    const download = await exported;
    expect(download.suggestedFilename()).toBe('progreso-rust-es.json');
    const progress = JSON.parse(await readFile(await download.path(), 'utf8'));
    expect(progress.completedChapters['ch04-01']).toBe(true);

    page.once('dialog', dialog => dialog.accept());
    await page.locator('#trpl-progress-reset').click();
    await expect(page.locator('#trpl-progress-chapters')).toContainText(`0 de ${TOTAL_CHAPTERS}`);
    await expect(page.locator('[data-complete-chapter="ch04-01"]')).toHaveAttribute('aria-pressed', 'false');
  });

  test('el enlace de continuar apunta a la última sección visitada', async ({ page }) => {
    await clearAndOpen(page);
    await page.locator('#trpl-interactive-toggle').click();
    await page.goto('/ch04-02-references-and-borrowing.html');
    await expect(page.locator('#trpl-progress-continue')).toHaveAttribute('href', /ch04-02-references-and-borrowing\.html$/);
  });

  test('leer en modo clásico no crea ni sobrescribe el punto de reanudación', async ({ page }) => {
    await clearAndOpen(page);
    expect(await page.evaluate(() => localStorage.getItem('trpl-es-progress-v1'))).toBeNull();
    await page.locator('#trpl-interactive-toggle').click();
    const saved = await page.evaluate(() => localStorage.getItem('trpl-es-progress-v1'));
    await page.locator('#trpl-interactive-toggle').click();
    await page.goto('/ch04-02-references-and-borrowing.html');
    expect(await page.evaluate(() => localStorage.getItem('trpl-es-progress-v1'))).toBe(saved);
  });

  test('el progreso recuerda las anclas solo con el modo activo', async ({ page }) => {
    await clearAndOpen(page);
    await page.locator('#trpl-interactive-toggle').click();
    await page.evaluate(() => { location.hash = 'the-stack-and-the-heap'; });
    await expect.poll(() => page.evaluate(() => JSON.parse(localStorage.getItem('trpl-es-progress-v1')).lastPath))
      .toContain('#the-stack-and-the-heap');
    await page.locator('#trpl-interactive-toggle').click();
    const saved = await page.evaluate(() => localStorage.getItem('trpl-es-progress-v1'));
    await page.evaluate(() => { location.hash = ''; });
    expect(await page.evaluate(() => localStorage.getItem('trpl-es-progress-v1'))).toBe(saved);
  });

  test('las respuestas cortas y los errores de línea se evalúan en el capítulo 3', async ({ page }) => {
    await page.goto('/ch03-03-how-functions-work.html');
    await page.evaluate(() => localStorage.clear());
    await page.reload();
    await page.locator('#trpl-interactive-toggle').click();

    const short = page.locator('[data-quiz-id="brown-ch03-03-fn-keyword"]');
    await short.locator('.trpl-short-input').fill('fn');
    await short.locator('.trpl-quiz-check').click();
    await expect(short.locator('.trpl-quiz-feedback')).toContainText('Correcto');

    await page.goto('/ch03-02-data-types.html');
    await expect(page.locator('#trpl-interactive-toggle')).toHaveAttribute('aria-pressed', 'true');
    const tracing = page.locator('[data-quiz-id="brown-ch03-02-fsize"]');
    await tracing.getByRole('radio', { name: 'No compila.' }).check();
    await tracing.locator('.trpl-tracing-line').fill('2');
    await tracing.locator('.trpl-quiz-check').click();
    await expect(tracing.locator('.trpl-quiz-feedback')).toContainText('Correcto');
  });

  test('la selección múltiple puntúa el conjunto completo y explica cada elección', async ({ page }) => {
    await clearAndOpen(page);
    await page.locator('#trpl-interactive-toggle').click();
    const quiz = page.locator('[data-quiz-id="brown-ch04-01-ub-multiselect"]');
    await expect(quiz.locator('input[type="checkbox"]')).toHaveCount(4);

    for (const value of ['a', 'b', 'c']) {
      await quiz.locator(`input[value="${value}"]`).check();
    }
    await quiz.locator('.trpl-quiz-check').click();
    await expect(quiz.locator('.trpl-quiz-feedback')).toContainText('Correcto');

    await quiz.locator('.trpl-quiz-retry').click();
    await quiz.locator('input[value="a"]').check();
    await quiz.locator('input[value="d"]').check();
    await quiz.locator('.trpl-quiz-check').click();
    await expect(quiz.locator('.trpl-quiz-feedback')).toContainText('Aún no');
    await expect(quiz.locator('.trpl-quiz-feedback-list li')).toHaveCount(2);
    await expect(quiz.locator('.trpl-quiz-feedback')).toContainText('Aquí b deja de usarse');
    await expect(quiz.locator('.trpl-quiz-feedback')).toContainText('La respuesta correcta es');
  });

  test('el enlace directo a la primera actividad activa el modo interactivo', async ({ page }) => {
    await page.goto('/');
    await page.getByRole('link', { name: 'ir directamente a la primera actividad' }).click();
    await expect(page).toHaveURL(/ch03-01-variables-and-mutability\.html$/);
    await expect(page.locator('#trpl-interactive-toggle')).toHaveAttribute('aria-pressed', 'true');
    await expect(page.locator('.interactive-only').first()).toBeVisible();
  });

  test('la página de compilación evalúa respuestas cortas y recorre sus visualizaciones', async ({ page }) => {
    await page.goto('/como-funciona-la-compilacion.html');
    await page.evaluate(() => localStorage.clear());
    await page.reload();
    await page.locator('#trpl-interactive-toggle').click();
    await expect(page.locator('.trpl-quiz')).toHaveCount(9);
    await expect(page.locator('.trpl-viz')).toHaveCount(2);

    const short = page.locator('[data-quiz-id="ch01-cargo-check-short"]');
    await short.locator('.trpl-short-input').fill('cargo build');
    await short.locator('.trpl-quiz-check').click();
    await expect(short.locator('.trpl-quiz-feedback')).toContainText('Aún no');
    await expect(short.locator('.trpl-quiz-feedback')).toContainText('La respuesta correcta es');
    await short.locator('.trpl-quiz-retry').click();
    await short.locator('.trpl-short-input').fill('cargo check');
    await short.locator('.trpl-quiz-check').click();
    await expect(short.locator('.trpl-quiz-feedback')).toContainText('Correcto');

    const pipeline = page.locator('[data-viz-id="ch01-pipeline"]');
    await expect(pipeline.locator('.trpl-viz-status')).toHaveText('Paso 1 de 5');
    await pipeline.locator('[data-viz-next]').click();
    await expect(pipeline.locator('.trpl-viz-status')).toHaveText('Paso 2 de 5');
    await expect(pipeline.locator('.trpl-viz-step[data-step="2"]')).toBeVisible();
    await pipeline.locator('[data-viz-prev]').click();
    await expect(pipeline.locator('.trpl-viz-status')).toHaveText('Paso 1 de 5');
  });

  test('una respuesta corta exige el comando exacto y ofrece retroalimentación', async ({ page }) => {
    await page.goto('/como-funciona-la-compilacion.html');
    await page.evaluate(() => localStorage.clear());
    await page.reload();
    await page.locator('#trpl-interactive-toggle').click();
    const short = page.locator('[data-quiz-id="ch01-explain-short"]');
    await short.locator('.trpl-short-input').fill('rustc --explain');
    await short.locator('.trpl-quiz-check').click();
    await expect(short.locator('.trpl-quiz-feedback')).toContainText('Aún no');
    await short.locator('.trpl-quiz-retry').click();
    await short.locator('.trpl-short-input').fill('rustc --explain E0308');
    await short.locator('.trpl-quiz-check').click();
    await expect(short.locator('.trpl-quiz-feedback')).toContainText('Correcto');
  });

  test('en móvil no hay desbordamiento horizontal y el toggle es accesible', async ({ page }) => {
    await page.setViewportSize({ width: 390, height: 844 });
    await clearAndOpen(page);
    const toggle = page.locator('#trpl-interactive-toggle');
    await expect(toggle).toBeVisible();
    await expect(toggle).toHaveAttribute('aria-label', 'Activar modo interactivo');
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
    expect(overflow).toBeLessThanOrEqual(1);
  });
});
