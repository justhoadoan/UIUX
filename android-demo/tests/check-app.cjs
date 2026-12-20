// Run with Node and playwright-core. Pass a standalone HTML path to test another build.
const assert = require('node:assert/strict');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require(process.env.PLAYWRIGHT_CORE || 'playwright-core');

const html = path.resolve(process.argv[2] || path.join(__dirname, '../dist/SoCho-Demo.html'));

async function run(browser) {
  const page = await browser.newPage({
    hasTouch: true, isMobile: true, offline: true, locale: 'vi-VN',
    viewport: { width: 360, height: 640 },
  });
  const errors = [];
  page.setDefaultTimeout(4000);
  page.on('pageerror', error => errors.push(error.message));
  page.on('request', request => {
    if (/^https?:/.test(request.url())) errors.push('Unexpected network request: ' + request.url());
  });
  await page.addInitScript(() => {
    window.SoCho = {
      read: key => localStorage.getItem(key),
      write(key, value) {
        localStorage.setItem(key, value);
        return true;
      },
      save(name, json) {
        window.testBackup = {name, json};
        window.backupDone(true);
      },
    };
  });
  await page.goto(pathToFileURL(html).href);
  await page.evaluate(() => document.fonts.ready);

  const el = selector => page.locator(selector);
  const app = selector => el('#app ' + selector);
  const action = name => app('[data-action="' + name + '"]:visible').first().tap();
  const text = selector => app(selector).innerText();
  const screen = code => app('[data-screen="' + code + '"]').waitFor();
  const back = async () => assert.equal(await page.evaluate(() => window.soChoBack()), true);
  await screen('w01');
  assert.equal(await el('[data-scenario]:visible').count(), 0);
  assert.equal(await el('#demo-open').count(), 0);
  await action('go:w19');
  await app('.menu-row').filter({hasText:'Dữ liệu mẫu'}).tap();
  await app('.dialog').waitFor();
  await back();
  await action('go:w14');
  assert.deepEqual(await app('.customer-name').allTextContents(), ['Bà Tư', 'Chị Hai']);
  await action('remind:tu');
  await action('change-recipient');
  await app('[name=search]').fill('ao xanh');
  await action('remind:hai');
  await action('reminder-choice');
  assert.match(await text('[data-message-preview]'), /Chị Hai.*150\.000/);
  await back();
  await back();
  await back();
  await action('go:w17');
  await action('sync-now');
  await app('[data-cloud-status]').filter({hasText:'Đã đồng bộ'}).waitFor();
  await action('backup-setting:daily');
  await action('backup-history');
  await app('[data-dialog-option="0"]').tap();
  await app('[data-dialog-option="0"]').tap();
  await action('export-backup');
  const {name, json} = await page.evaluate(() => window.testBackup);
  const ledger = JSON.parse(json).ledger;
  assert.equal(ledger.scenario, 'demo');
  assert.equal(ledger.backupDemo.daily, false);
  await action('go:w18');
  await app('[name=backupFile]').setInputFiles({name, mimeType:'application/json', buffer:Buffer.from(json)});
  await app('[name=restoreConsent]').check();
  await action('restore-backup');
  await app('[data-dialog-option="0"]').tap();
  await screen('w17');
  assert.deepEqual(errors, []);
  console.log('PASS supplied Android app, recipient picker, simulated sync, native JSON export and restore');
}

(async () => {
  const browser = await chromium.launch(process.env.CHROME_PATH
    ? { executablePath: process.env.CHROME_PATH } : { channel: 'chrome' });
  try { await run(browser); } finally { await browser.close(); }
})().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
