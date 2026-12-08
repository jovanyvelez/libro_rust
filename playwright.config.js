const { defineConfig } = require('@playwright/test');

module.exports = defineConfig({
  testDir: './tests',
  timeout: 30000,
  fullyParallel: false,
  reporter: [['list']],
  use: {
    baseURL: 'http://127.0.0.1:8766',
    headless: true,
    trace: 'retain-on-failure',
  },
  webServer: {
    command: 'python3 -m http.server 8766 --bind 127.0.0.1 -d book',
    url: 'http://127.0.0.1:8766/ch04-01-what-is-ownership.html',
    reuseExistingServer: true,
    timeout: 30000,
  },
});
