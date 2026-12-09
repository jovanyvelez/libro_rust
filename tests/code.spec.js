const { test, expect } = require('@playwright/test');

test.use({ permissions: ['clipboard-read', 'clipboard-write'] });

test('el código mostrado y el copiado coinciden y conservan la sintaxis ASCII', async ({ page }) => {
  await page.goto('/ch04-01-what-is-ownership.html');
  await page.evaluate(() => localStorage.clear());
  await page.reload();
  await page.locator('#trpl-interactive-toggle').click();

  for (const quizId of ['ch04-01-move', 'brown-ch04-01-move-tracing']) {
    const pre = page.locator(`.trpl-quiz[data-quiz-id="${quizId}"] pre`).first();
    const code = pre.locator('code');
    const shown = await code.innerText();
    expect(shown).not.toMatch(/[“”‘’\u00a0\u200b]/);
    await pre.hover();
    await expect(pre.locator('.clip-button')).toBeVisible();
    await pre.locator('.clip-button').click();
    const copied = await page.evaluate(() => navigator.clipboard.readText());
    expect(copied).toBe(shown);
  }
});
