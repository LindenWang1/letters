#!/usr/bin/env node
// Browser smoke test for Little Letters.
//
// Serves the repo on a local port, opens every page at desktop and phone sizes (and once with reduced motion),
// opens the letter and every gift on each card (then the P.S. they unlock), builds a card in the editor and downloads
// it, opens a hostile card link to check it can't run code, and fails on any console error, page error, failed request,
// or broken step.
//
//   npm install --no-save playwright && npx playwright install chromium
//   node tests/smoke.js
//
// Set CHROMIUM_PATH to use a Chromium that is already installed. Pass card names (for example `holidays`) to
// test only those cards.

const http = require("http");
const fs = require("fs");
const path = require("path");
const { chromium } = require("playwright");

const ROOT = path.resolve(__dirname, "..");
const CARDS = process.argv.slice(2).length ? process.argv.slice(2) : ["thanksgiving", "holidays"];
const SIZES = {
  desktop: { viewport: { width: 1366, height: 820 } },
  phone: { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2 },
};
const TYPES = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".png": "image/png", ".webp": "image/webp", ".json": "application/json", ".svg": "image/svg+xml" };

const failures = [];
const check = (ok, message) => { if (!ok) failures.push(message); };

function serve() {
  const server = http.createServer((req, res) => {
    let file = path.join(ROOT, decodeURIComponent(new URL(req.url, "http://x").pathname));
    if (!file.startsWith(ROOT)) { res.writeHead(403); return res.end(); }
    if (fs.existsSync(file) && fs.statSync(file).isDirectory()) file = path.join(file, "index.html");
    if (!fs.existsSync(file)) { res.writeHead(404); return res.end(); }
    res.writeHead(200, { "Content-Type": TYPES[path.extname(file)] || "application/octet-stream" });
    fs.createReadStream(file).pipe(res);
  });
  return new Promise((resolve) => server.listen(0, "127.0.0.1", () => resolve(server)));
}

async function newContext(browser, size, extra = {}) {
  const context = await browser.newContext({ ...SIZES[size], acceptDownloads: true, ...extra });
  context.errors = [];
  context.on("page", (page) => {
    page.on("console", (m) => { if (m.type() === "error") context.errors.push(`${page.url()} :: ${m.text()}`); });
    page.on("pageerror", (e) => context.errors.push(`${page.url()} :: ${e.message}`));
    page.on("requestfailed", (r) => { if (!/fonts\.(googleapis|gstatic)/.test(r.url())) context.errors.push(`request failed: ${r.url()}`); });
    page.on("response", (r) => { if (r.status() >= 400) context.errors.push(`HTTP ${r.status()}: ${r.url()}`); });
  });
  return context;
}

async function openEverything(page, label) {
  await page.click(".item.env");
  await page.waitForSelector("#modal:not([hidden])");
  await page.waitForTimeout(600);
  await page.click("#modal .close");
  await page.waitForTimeout(700);
  check(await page.isHidden("#modal"), `${label}: the letter closes`);
  const gifts = await page.$$eval(".stage .item:not(.env)", (els) => els.filter((e) => e.offsetParent).map((e) => e.dataset.open));
  check(gifts.length >= 4, `${label}: the desk shows its gifts (found ${gifts.length})`);
  for (const gift of gifts) {
    await page.click(`.stage .item[data-open="${gift}"]`);
    await page.waitForTimeout(700);
    check(!(await page.isHidden("#modal")), `${label}: ${gift} opens`);
    await page.keyboard.press("Escape");
    await page.waitForTimeout(400);
    if (!(await page.isHidden("#modal"))) { await page.keyboard.press("Escape"); await page.waitForTimeout(400); }
    check(await page.isHidden("#modal"), `${label}: Escape closes ${gift}`);
  }
  // Each closed gift folds back into the desk and leaves nothing behind; the gift box's tag names them
  await page.waitForTimeout(900);
  check(!(await page.$(".fold-copy")), `${label}: closed gifts leave nothing on the page`);
  check(/^for \S/.test(await page.$eval("#boxTag", (t) => t.textContent)), `${label}: the gift box's tag names them`);
  // With every gift open, the envelope glows and the letter gains its P.S.
  check(await page.$eval(".item.env", (e) => e.classList.contains("next")), `${label}: the envelope glows once every gift is open`);
  await page.click(".item.env");
  await page.waitForSelector("#modal:not([hidden])");
  await page.waitForTimeout(600);
  const cover = page.locator('#sheetBody button:has-text("Open the Card")'); // a card with a cover shows it before the letter
  if (await cover.count()) { await cover.click(); await page.waitForTimeout(600); }
  check(!!(await page.$("#sheetBody .letter-ps")), `${label}: the letter shows its P.S.`);
  await page.click("#modal .close");
  await page.waitForTimeout(700);
  check(!(await page.$eval(".item.env", (e) => e.classList.contains("next"))), `${label}: the envelope settles after the P.S. is read`);
}

async function buildAndDownload(page, base, card, label, outDir) {
  await page.goto(`${base}/${card}/#create`, { waitUntil: "networkidle" });
  await page.waitForTimeout(600);
  await page.click(".ed-choice button:nth-child(2)");
  await page.waitForTimeout(400);
  await page.locator(".editor input[type=text]").first().fill("Sam");
  for (let i = 0; i < 4; i++) {
    const next = page.locator('.ed-nav .btn:has-text("Continue")');
    if (await next.isVisible()) await next.click();
    await page.waitForTimeout(400);
  }
  const button = page.locator('button:has-text("Download Private Card")');
  if (!(await button.count())) return check(false, `${label}: the Send step has a download button`);
  const [download] = await Promise.all([page.waitForEvent("download"), button.click()]);
  const file = path.join(outDir, `${card}-download.html`);
  await download.saveAs(file);
  const html = fs.readFileSync(file, "utf8");
  check(/"to": "Sam"/.test(html), `${label}: the download carries the name`);
  check(!/id="createBar"/.test(html), `${label}: the download has no create buttons`);
}

// A card link whose every value carries markup, and whose photos have quotes in their https address, must not run
// any code or add any attribute to the page, even after the snow globe hands a photo back to the desk.
async function hostileLink(page, base, card, label) {
  const bad = '"><img src=x onerror="window.__pwned=1"><svg onload="window.__pwned=1"></svg>';
  const photo = 'https://example.invalid/p.png" onerror="window.__pwned=1" x="';
  await page.goto(`${base}/${card}/`, { waitUntil: "networkidle" });
  const sample = await page.evaluate(() => JSON.parse(JSON.stringify(window.CARD)));
  const poison = (v) => Array.isArray(v) ? v.map(poison)
    : v && typeof v === "object" ? Object.fromEntries(Object.entries(v).map(([k, x]) => [k, poison(x)]))
    : typeof v === "string" ? v + bad : v;
  const c = poison(sample);
  c.photos = { ...(c.photos || {}), enabled: true, items: [{ src: photo, caption: bad }] };
  if (c.globe) c.globe = { ...c.globe, enabled: true, reveal: "photo", items: [{ src: photo, caption: bad, note: bad }] };
  const link = Buffer.from(JSON.stringify(c)).toString("base64url");
  await page.goto(`${base}/${card}/?hostile#u=${link}`, { waitUntil: "networkidle" });
  const gifts = await page.$$eval(".stage .item", (els) => els.filter((e) => e.offsetParent).map((e) => e.dataset.open));
  for (const gift of gifts) {
    await page.click(`.stage .item[data-open="${gift}"]`, { force: true });
    await page.waitForTimeout(gift === "globe" ? 6500 : 500);
    if (gift === "globe" && await page.isVisible(".g-take")) { await page.click(".g-take"); await page.waitForTimeout(800); }
    for (let i = 0; i < 2 && !(await page.isHidden("#modal")); i++) { await page.keyboard.press("Escape"); await page.waitForTimeout(400); }
  }
  const found = await page.evaluate(() => ({ ran: !!window.__pwned, attrs: document.querySelectorAll("[onerror],[onload]").length }));
  check(!found.ran && !found.attrs, `${label}: a hostile link stays inert (ran: ${found.ran}, injected attributes: ${found.attrs})`);
}

(async () => {
  const server = await serve();
  const base = `http://127.0.0.1:${server.address().port}`;
  const outDir = fs.mkdtempSync(path.join(require("os").tmpdir(), "letters-smoke-"));
  const browser = await chromium.launch({
    executablePath: process.env.CHROMIUM_PATH || undefined,
    args: ["--autoplay-policy=no-user-gesture-required"],
  });
  try {
    for (const size of Object.keys(SIZES)) {
      const context = await newContext(browser, size);
      const page = await context.newPage();
      for (const url of ["/", ...CARDS.flatMap((c) => [`/${c}/create.html`, `/${c}/customize.html`])]) {
        await page.goto(base + url, { waitUntil: "networkidle" });
      }
      for (const card of CARDS) {
        await page.goto(`${base}/${card}/`, { waitUntil: "networkidle" });
        await openEverything(page, `${card} (${size})`);
        await buildAndDownload(page, base, card, `${card} editor (${size})`, outDir);
      }
      failures.push(...context.errors.map((e) => `${size}: ${e}`));
      await context.close();
    }
    const context = await newContext(browser, "phone", { reducedMotion: "reduce" });
    const page = await context.newPage();
    for (const card of CARDS) {
      await page.goto(`${base}/${card}/`, { waitUntil: "networkidle" });
      await openEverything(page, `${card} (reduced motion)`);
    }
    failures.push(...context.errors.map((e) => `reduced motion: ${e}`));
    // The hostile link's made-up photo addresses fail to load on purpose; only real page errors count here
    const hostile = await newContext(browser, "desktop");
    const hostilePage = await hostile.newPage();
    for (const card of CARDS) await hostileLink(hostilePage, base, card, `${card} hostile link`);
    failures.push(...hostile.errors.filter((e) => !/Failed to load resource|HTTP 404|request failed/.test(e)).map((e) => `hostile link: ${e}`));
  } finally {
    await browser.close();
    server.close();
    fs.rmSync(outDir, { recursive: true, force: true });
  }
  if (failures.length) {
    console.error(`${failures.length} problem(s):\n- ${failures.join("\n- ")}`);
    process.exit(1);
  }
  console.log(`All clear: ${CARDS.join(" and ")} at desktop, phone, and reduced motion.`);
})().catch((e) => { console.error(e); process.exit(1); });
