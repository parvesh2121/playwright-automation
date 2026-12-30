import { test, expect } from '@playwright/test';

test.beforeEach(async ({ page }) => {
  await page.setContent(`
    <form>
      <label>Email <input type="email" required></label>
      <button>Subscribe</button>
    </form>
    <output></output>
    <script>
      document.querySelector('form').onsubmit = event => {
        event.preventDefault();
        document.querySelector('output').textContent = 'Subscribed';
      };
    </script>
  `);
});

test('accepts a valid email', async ({ page }) => {
  await page.getByLabel('Email').fill('reader@example.com');
  await page.getByRole('button', { name: 'Subscribe' }).click();
  await expect(page.getByRole('status')).toHaveText('Subscribed');
});

test('blocks an invalid email', async ({ page }) => {
  await page.getByLabel('Email').fill('invalid');
  await page.getByRole('button', { name: 'Subscribe' }).click();
  await expect(page.locator('input:invalid')).toBeVisible();
  await expect(page.getByRole('status')).toBeEmpty();
});

test('allows correction after an empty submission', async ({ page }) => {
  const email = page.getByLabel('Email');
  await page.getByRole('button', { name: 'Subscribe' }).click();
  await expect(email).toBeFocused();
  await expect(page.getByRole('status')).toBeEmpty();
  await email.fill('reader@example.com');
  await email.press('Enter');
  await expect(page.getByRole('status')).toHaveText('Subscribed');
});
