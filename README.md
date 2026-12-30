# AI-drivenPlaywriteTestAutomation

Run `npm test` in this workspace. The three examples in `tests/signup.spec.ts` use an in-memory form and require no external service.

## Fresh setup

With Node.js 24 and npm installed, run these commands in the project directory.

```sh
npm ci
npx playwright install chromium
npm run typecheck
npm test
```

The configuration falls back to /usr/bin/chromium when the bundled browser is absent.

## Run and debug

- `npm run test:ui` opens interactive mode.
- `npm test -- --headed` shows the browser.
- `npm run report` opens the latest HTML report. Failed tests retain screenshots and traces under test-results/.

## Test your application

Create a new file such as `tests/home.spec.ts`. Replace the example heading with one from your home page.

```ts
import { test, expect } from '@playwright/test';

test('shows the home page', async ({ page }) => {
  await page.goto('/');
  await expect(page.getByRole('heading', { name: 'Welcome' })).toBeVisible();
});
```

Start your app separately and run `BASE_URL=http://localhost:3000 npm test` with its actual address. BASE_URL applies to relative navigation. The sample form stays local.

## GitHub Actions

Pushes to main, pull requests and manual runs trigger type checking and Chromium tests. Download the HTML report from the workflow run within seven days.

## Generate a test plan

After npm ci, set OPENAI_API_KEY through your shell or secret manager. AI_MODEL defaults to gpt-4.1-mini. Only the planning command calls OpenAI. It sends the supplied requirement and may incur API charges. Use synthetic examples without secrets or personal data.

```sh
npm run ai:plan -- "A visitor must enter a valid email to subscribe. Empty and malformed addresses must be rejected."
```

Open the timestamped JSON draft in test-plans/. Check assumptions, priorities, steps and expected outcomes before turning approved scenarios into Playwright tests. Drafts stay out of Git and are never executed. The command accepts up to 4,000 characters and validates up to ten scenarios per response.

Run npm run test:ai for offline planner tests. GitHub Actions runs these alongside the browser suite without API credentials.
