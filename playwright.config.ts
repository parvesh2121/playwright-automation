import { defineConfig, chromium } from '@playwright/test';
import { existsSync } from 'node:fs';

const systemBrowser = '/usr/bin/chromium';
const useSystem = !existsSync(chromium.executablePath()) && existsSync(systemBrowser);

export default defineConfig({
  testDir: './tests',
  forbidOnly: !!process.env.CI,
  reporter: [['list'], ['html', { open: 'never' }]],
  use: {
    baseURL: process.env.BASE_URL,
    launchOptions: useSystem ? { executablePath: systemBrowser } : {},
    screenshot: 'only-on-failure',
    trace: 'retain-on-failure',
  },
});
