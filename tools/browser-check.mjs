// Optional development verification. Playwright is not shipped with the site.
import fs from 'node:fs/promises';
import path from 'node:path';
import assert from 'node:assert/strict';

const { chromium, webkit } = await import(process.env.PLAYWRIGHT_MODULE || 'playwright');
const base = process.argv[2] || 'http://127.0.0.1:8765';
const output = path.resolve(process.argv[3] || 'browser-results');
await fs.mkdir(output, { recursive: true });
const results = [];
const errors = [];
const locales = { ru: '/', en: '/en/', kk: '/kk/' };

async function check(name, action) {
  try {
    const details = await action();
    results.push({ name, status: 'PASS', details: details || '' });
  } catch (error) {
    results.push({ name, status: 'FAIL', details: error.message });
  }
}

for (const [engine, browserType] of Object.entries({ chromium, webkit })) {
  const browser = await browserType.launch({ headless: true });
  const context = await browser.newContext({ reducedMotion: 'reduce' });
  const page = await context.newPage();
  page.setDefaultTimeout(8000);
  page.on('pageerror', error => errors.push({ engine, message: error.message }));
  page.on('requestfailed', request => errors.push({ engine, message: request.url() + ': ' + request.failure().errorText }));

  await check(`${engine}: all locales, metadata, assets and 4 viewports`, async () => {
    for (const [locale, route] of Object.entries(locales)) {
      for (const width of [375, 390, 768, 1440]) {
        await page.setViewportSize({ width, height: 960 });
        const response = await page.goto(base + route);
        assert.equal(response.status(), 200);
        assert.equal(await page.locator('html').getAttribute('lang'), locale);
        assert.equal(await page.locator('h1').count(), 1);
        const overflow = await page.evaluate(() => ({ scroll: document.documentElement.scrollWidth, viewport: innerWidth }));
        assert(overflow.scroll <= overflow.viewport, `${locale} ${width}px overflow ${JSON.stringify(overflow)}`);

      }
    }
    return '12 layout and locale combinations';
  });

  await check(`${engine}: locale switches preserve every section`, async () => {
    await page.setViewportSize({ width: 1440, height: 960 });
    for (const section of ['education', 'projects', 'experience', 'about', 'plans', 'contact']) {
      await page.goto(`${base}/#${section}`);
      for (const language of ['en', 'kk', 'ru']) {
        await page.locator(`[data-language="${language}"]`).click();
        await page.waitForURL(url => url.hash === `#${section}` && url.pathname === locales[language] + 'index.html');
        assert.equal(await page.locator('html').getAttribute('lang'), language);
      }
    }
    return '18 transitions per engine';
  });

  await check(`${engine}: keyboard skip link`, async () => {
    await page.goto(base + '/');
    // On macOS WebKit, Option+Tab follows Safari's native link traversal.
    await page.keyboard.press(engine === 'webkit' ? 'Alt+Tab' : 'Tab');
    assert.equal(await page.locator(':focus').getAttribute('class'), 'skip-link');
    await page.keyboard.press('Enter');
    assert.equal(await page.locator(':focus').getAttribute('id'), 'main');
  });

  await check(`${engine}: mobile menu, section focus and Escape`, async () => {
    await page.setViewportSize({ width: 390, height: 844 });
    await page.goto(base + '/kk/');
    const toggle = page.locator('.menu-toggle');
    await toggle.click();
    assert.equal(await toggle.getAttribute('aria-expanded'), 'true');
    await page.keyboard.press('Escape');
    assert.equal(await toggle.getAttribute('aria-expanded'), 'false');
    assert.equal(await page.locator(':focus').getAttribute('class'), 'menu-toggle');
    await toggle.click();
    await page.locator('.main-nav a[href="#projects"]').click();
    assert.equal(await toggle.getAttribute('aria-expanded'), 'false');
    assert.equal(await page.locator(':focus').getAttribute('id'), 'projects');
    await page.setViewportSize({ width: 1440, height: 960 });
    assert.equal(await toggle.isVisible(), false);
  });

  await check(`${engine}: assets via HTTP`, async () => {
    for (const asset of ['/assets/style.css', '/assets/app.js', '/assets/favicon.svg', '/404.html']) {
      const response = await context.request.get(base + asset);
      assert.equal(response.status(), 200);
    }
  });

  await check(`${engine}: visible text contrast`, async () => {
    await page.setViewportSize({ width: 1440, height: 1000 });
    await page.goto(base + '/');
    const failures = await page.evaluate(() => {
      const rgb = value => (value.match(/[\d.]+/g) || []).map(Number);
      const luminance = color => color.slice(0, 3)
        .map(value => { value /= 255; return value <= .04045 ? value / 12.92 : ((value + .055) / 1.055) ** 2.4; })
        .reduce((total, value, index) => total + value * [.2126, .7152, .0722][index], 0);
      const failures = [];
      for (const element of document.querySelectorAll('body *')) {
        if (element.closest('[aria-hidden="true"]') || !element.checkVisibility()
          || ![...element.childNodes].some(node => node.nodeType === 3 && node.textContent.trim())) continue;
        const style = getComputedStyle(element);
        let ancestor = element;
        let background;
        while (ancestor) {
          background = rgb(getComputedStyle(ancestor).backgroundColor);
          if (background.length === 3 || background[3] > 0) break;
          ancestor = ancestor.parentElement;
        }
        if (!ancestor) background = [255, 255, 255];
        const foregroundLuminance = luminance(rgb(style.color));
        const backgroundLuminance = luminance(background);
        const ratio = (Math.max(foregroundLuminance, backgroundLuminance) + .05)
          / (Math.min(foregroundLuminance, backgroundLuminance) + .05);
        const large = parseFloat(style.fontSize) >= 24
          || (parseFloat(style.fontSize) >= 18.66 && parseInt(style.fontWeight) >= 700);
        if (ratio < (large ? 3 : 4.5)) failures.push({ text: element.textContent.trim().slice(0, 50), ratio });
      }
      return failures;
    });
    assert.equal(failures.length, 0, JSON.stringify(failures));
    return 'Computed static text colors; decorative and hidden text excluded. Manual review also required.';
  });

  if (engine === 'chromium') {
    await page.setViewportSize({ width: 1440, height: 1000 });
    await page.goto(base + '/');
    await page.screenshot({ path: path.join(output, 'desktop.png'), fullPage: true });
    await page.setViewportSize({ width: 390, height: 844 });
    await page.goto(base + '/kk/');
    await page.screenshot({ path: path.join(output, 'mobile-kk.png'), fullPage: true });
    await page.setViewportSize({ width: 1440, height: 1000 });
    await page.goto(base + '/en/');
    await page.screenshot({ path: path.join(output, 'desktop-en.png'), fullPage: true });
  }

  const noScript = await browser.newContext({ javaScriptEnabled: false, viewport: { width: 390, height: 844 } });
  const plain = await noScript.newPage();
  await check(`${engine}: core content and language navigation without JavaScript`, async () => {
    await plain.goto(base + '/');
    assert.equal(await plain.locator('.main-nav').isVisible(), true);
    assert.equal(await plain.locator('.menu-toggle').isVisible(), false);
    await plain.locator('[data-language="en"]').click();
    assert.equal(await plain.locator('html').getAttribute('lang'), 'en');
    await plain.locator('.main-nav a[href="#education"]').click();
    assert(new URL(plain.url()).hash === '#education');
  });
  await browser.close();
}

results.push({ name: 'Browser runtime errors', status: errors.length ? 'FAIL' : 'PASS', details: errors });
await fs.writeFile(path.join(output, 'results.json'), JSON.stringify({ base, results }, null, 2));
console.log(JSON.stringify(results, null, 2));
if (results.some(result => result.status === 'FAIL')) process.exitCode = 1;
