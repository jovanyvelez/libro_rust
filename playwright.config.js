const { defineConfig } = require('@playwright/test');

module.exports = defineConfig({
  testDir: './tests',
  timeout: 60000,
  expect: { timeout: 10000 },
  retries: process.env.CI ? 1 : 0,
  fullyParallel: false,
  reporter: [['list']],
  use: {
    baseURL: 'http://127.0.0.1:18766',
    headless: true,
    trace: 'retain-on-failure',
  },
  webServer: [{
    command: './scripts/build.sh && python3 -m http.server 18766 --bind 127.0.0.1 -d book',
    url: 'http://127.0.0.1:18766/ch04-01-what-is-ownership.html',
    reuseExistingServer: false,
    timeout: 180000,
  }, {
    command: 'python3 -m http.server 18767 --bind 127.0.0.1 -d book-classic',
    url: 'http://127.0.0.1:18767/ch04-01-what-is-ownership.html',
    reuseExistingServer: false,
    timeout: 180000,
  }],
});
