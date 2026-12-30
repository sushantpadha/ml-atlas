// Chapter loading, the default view and saved progress, at both widths and in both themes.
import { chromium } from "playwright-core";
import { preview } from "vite";
import { strict as assert } from "node:assert";
import { mkdirSync, readdirSync, readFileSync } from "node:fs";
mkdirSync(".test-output", { recursive: true });
const app = await preview({
  preview: { host: "127.0.0.1", port: 0, open: false },
});
const base = app.resolvedUrls.local[0];
const browser = await chromium.launch({ channel: "chrome" });
const scripts = readdirSync("dist/assets").filter((f) => f.endsWith(".js"));
const ids = readdirSync("book/chapters").map((f) => f.slice(0, -4));
const outline = (id) =>
  [
    ...readFileSync("book/chapters/" + id + ".mdx", "utf8").matchAll(
      /<Section id="([^"]+)"/g,
    ),
  ].map((m) => m[1]);
const errors = [];
const pressed = (page) =>
  page.locator(".views [aria-pressed=true]").innerText();
const settle = (page) =>
  page.evaluate(
    () => new Promise((r) => requestAnimationFrame(() => setTimeout(r, 60))),
  );
async function open(options) {
  const context = await browser.newContext(options);
  const page = await context.newPage();
  page.setDefaultTimeout(10000);
  page.on("pageerror", (e) => errors.push(e.message));
  return page;
}
async function go(page, id) {
  await page.evaluate((id) => (location.hash = "/" + id), id);
  await page
    .locator('.permalink[href^="#/' + id.split("/")[0] + '/"]')
    .first()
    .waitFor();
}

async function read(width, colorScheme) {
  const name = width + colorScheme;
  const page = await open({
    viewport: { width, height: width === 390 ? 844 : 960 },
    colorScheme,
  });
  // Root "/" opens the welcome page with no active nav tab.
  await page.goto(base);
  await page.locator(".welcome-canvas").waitFor();
  assert.equal(
    await page.locator('nav[aria-label="Primary"] a[aria-current="page"]').count(),
    0,
  );
  assert.equal(
    await page.locator(".welcome-tour-link").getAttribute("href"),
    "#/map?view=tour",
  );
  await page.evaluate(() => document.fonts.ready);
  await page.screenshot({ path: ".test-output/welcome-" + name + ".png" });
  assert(await page.evaluate(() => document.body.scrollWidth <= innerWidth));

  // Navigate to map: starts in Modern LLMs view, loads no chapter chunks.
  await page.getByRole("link", { name: "Map", exact: true }).click();
  await page.locator(".preview h2").waitFor();
  assert.equal(await pressed(page), "Attention → Modern LLMs");
  assert.equal(
    await page.locator('nav[aria-label="Primary"] a[aria-current="page"]').innerText(),
    "Map",
  );
  const next = page.getByRole("link", { name: "Continue", exact: true });
  assert.equal(await next.getAttribute("href"), "#/tokens");
  const fetched = await page.evaluate(() =>
    performance.getEntriesByType("resource").map((r) => r.name),
  );
  assert.equal(
    fetched.filter((url) => /assets\/(tokens|scaling|heads|rope)-/.test(url)).length,
    0,
  );
  assert.equal(await page.locator(".map-tour-dock").count(), 0);
  assert.equal(await page.locator(".tour-banner").count(), 0);
  // Teal (--accent) must not appear outside the TinyCLIP tour.
  const colours = await page.evaluate(() => {
    const colour = (s) => {
      const el = document.querySelector(s);
      return el ? getComputedStyle(el).color : null;
    };
    const probe = document.createElement("i");
    probe.style.color = "var(--accent)";
    document.body.append(probe);
    const teal = getComputedStyle(probe).color;
    probe.remove();
    return [
      teal,
      colour(".views a"),
      colour(".outline sup"),
      colour(".preview h2"),
      colour(".node .label"),
    ];
  });
  assert(
    !colours.slice(1).filter(Boolean).includes(colours[0]),
    "teal outside the tour",
  );
  await page.evaluate(() => document.fonts.ready);
  await page.screenshot({ path: ".test-output/view-" + name + ".png" });
  assert(await page.evaluate(() => document.body.scrollWidth <= innerWidth));

  // Browser Back restores node selection on #/map and #/map?view=tour.
  if (width === 1440) {
    for (const startHash of ["#/map", "#/map?view=tour"]) {
      await page.evaluate((h) => (location.hash = h), startHash);
      await page.locator(".preview h2").waitFor();
      const before = await page.locator(".preview h2").innerText();
      await page.locator(".parts button").nth(1).click();
      await page.waitForFunction(
        (prev) => document.querySelector(".preview h2")?.textContent !== prev,
        before,
      );
      await page.goBack();
      await page.waitForFunction(
        (prev) => document.querySelector(".preview h2")?.textContent === prev,
        before,
      );
    }
  }

  // Prerequisite DAG: compact canvas in preview + focus-trapped expanded dialog.
  await page.evaluate(() => (location.hash = "#/map?view=llm&part=3&node=scaling"));
  await page.locator(".preview h2", { hasText: "square root" }).waitFor();
  await page.getByRole("button", { name: /How do I get there\?/ }).click();
  await page.locator(".prereq-canvas").waitFor();
  assert(page.url().includes("trace=1"), "trace=1 should be in URL");
  const expandBtn = page.getByRole("button", { name: "Expand", exact: true });
  await expandBtn.focus();
  await expandBtn.click();
  const dialog = page.getByRole("dialog", { name: /Prerequisite graph/ });
  await dialog.waitFor();
  assert(
    await page.evaluate(() =>
      document.querySelector('[role="dialog"]')?.contains(document.activeElement),
    ),
    "DAG dialog should take focus when opened",
  );
  await page.keyboard.press("Escape");
  await dialog.waitFor({ state: "hidden" });
  assert(
    await page.evaluate(() => document.activeElement?.textContent === "Expand"),
    "Closing DAG dialog should restore focus to Expand button",
  );
  await page.getByRole("button", { name: /How do I get there\?/ }).click();

  // Mega map: shared canvas with 2 kinds (Needs, Related), no legend or bottom inspector.
  if (width === 1440) {
    await page.locator(".zoom button", { hasText: "Mega" }).click();
    await page.locator(".mega-canvas").waitFor();
    assert(page.url().includes("mega=1"), "mega=1 should be in URL");
    assert.equal(await page.locator(".mega-chip").count(), 2);
    assert.equal(await page.locator(".mega-legend").count(), 0);
    assert.equal(await page.locator(".mega-inspector").count(), 0);
    // Chapter with several relations (scaling has 5) lists all of them in the card.
    const metaText = await page.locator(".mega-hc-meta").innerText();
    const expectedCount = Number(metaText.match(/(\d+)\s+links?/)?.[1] ?? 0);
    assert(expectedCount > 1, "expected multiple relations for scaling");
    assert.equal(await page.locator(".mega-hc-rel").count(), expectedCount);
    assert.equal(await page.locator(".mega-hc-rel .mega-hc-target[href^='#/']").count(), expectedCount);
    assert.equal(await page.locator(".mega-hc-rel .mega-hc-kind").count(), expectedCount);
    assert.equal(await page.locator(".mega-hc-rel .mega-hc-why").count(), expectedCount);
    // Hovering and wheel-scrolling the card keeps it on the same chapter.
    const cardTitle = await page.locator(".mega-hc-head strong").innerText();
    const listBox = await page.locator(".mega-hc-list").boundingBox();
    assert(listBox, "mega-hc-list should be visible");
    await page.mouse.move(listBox.x + listBox.width / 2, listBox.y + listBox.height / 2);
    await page.mouse.wheel(0, 240);
    await settle(page);
    assert.equal(await page.locator(".mega-hc-head strong").innerText(), cardTitle);
    // Keyboard ArrowDown inside the card does not switch chapters; Escape returns focus to stage.
    await page.locator(".mega-hc-list").focus();
    await page.keyboard.press("ArrowDown");
    await settle(page);
    assert.equal(await page.locator(".mega-hc-head strong").innerText(), cardTitle);
    await page.keyboard.press("Escape");
    assert(
      await page.evaluate(() =>
        document.activeElement?.classList.contains("mega-stage"),
      ),
      "Escape in card should return focus to mega-stage",
    );
    await page.screenshot({ path: ".test-output/mega-" + name + ".png" });
    await page.locator(".mega-zoom-controls button[aria-label='Zoom in mega map']").click();
    await page.locator(".mega-zoom-controls .mega-fit-btn").click();
    assert(await page.evaluate(() => document.body.scrollWidth <= innerWidth));
    await page.locator(".zoom button", { hasText: "Mega" }).click();
    // Search Escape blurs input so "?" immediately opens Shortcuts modal.
    const searchBox = page.getByRole("searchbox", { name: "Search", exact: true });
    await searchBox.focus();
    await searchBox.fill("attention");
    await page.keyboard.press("Escape");
    await page.keyboard.press("?");
    await page.getByRole("dialog", { name: "Keyboard shortcuts" }).waitFor();
    await page.keyboard.press("Escape");
  } else {
    await page.locator(".mega-mobile-btn").click();
    await page.locator(".mega-canvas").waitFor();
    const box = await page.locator(".mega-canvas").boundingBox();
    assert(box && box.y < 520, "Mega map canvas should appear above the fold on phone");
    const metaText = await page.locator(".mega-hc-meta").innerText();
    const expectedCount = Number(metaText.match(/(\d+)\s+links?/)?.[1] ?? 0);
    assert(expectedCount > 1, "expected multiple relations on phone");
    assert.equal(await page.locator(".mega-hc-rel").count(), expectedCount);
    await page.screenshot({ path: ".test-output/mega-" + name + ".png" });
    assert(await page.evaluate(() => document.body.scrollWidth <= innerWidth));
    await page.locator(".mega-mobile-btn").click();
  }

  if (width === 1440) {
    const size = (selector, side) =>
      page
        .locator(selector)
        .evaluate((e, s) => e.getBoundingClientRect()[s], side);
    assert((await size("#root > header", "height")) <= 52);
    assert((await size(".parts", "width")) <= 240);
    assert((await size(".preview", "width")) <= 320);
  }

  // The service worker holds every script before the reader goes offline.
  await page.evaluate(() => navigator.serviceWorker.ready.then(() => {}));
  await page.waitForFunction(
    () => navigator.serviceWorker.controller?.state === "activated",
  );
  const cached = await page.evaluate(async () => {
    const [key] = await caches.keys();
    return (await (await caches.open(key)).keys()).map((r) => r.url);
  });
  for (const file of scripts)
    assert(
      cached.some((url) => url.endsWith("/" + file)),
      "not cached: " + file,
    );
  await page.context().setOffline(true);
  await page.reload();
  await page.locator(".preview h2").waitFor();

  // Full-text search finds a chapter that was never opened.
  const search = page.getByRole("searchbox", { name: "Search", exact: true });
  await search.fill("the ferry left the pier");
  await page.locator(".matches a").filter({ hasText: "Tokens" }).click();
  await page.locator("section#rows").waitFor();
  assert.match(
    await page.locator("article h1 + .reading-time").innerText(),
    /^[\d,]+ words · \d+ min read$/,
  );
  await page.getByText("Modern LLMs 1", { exact: false }).waitFor();
  await page
    .locator("article > p")
    .filter({ hasText: "Next in this view" })
    .getByRole("link", { name: "Embeddings", exact: true })
    .waitFor();
  const reference = page.locator("article .xref").first();
  await reference.locator("a").hover();
  await reference.locator(".hint").waitFor();

  // A tick made as soon as the chapter appears keeps the "reading" entry.
  await page.evaluate(async () => {
    const ticked = new Promise((resolve) =>
      new MutationObserver((_, observer) => {
        const box = document.querySelector(
          "article section#corner > label input",
        );
        if (!box) return;
        observer.disconnect();
        box.click();
        resolve();
      }).observe(document.body, { childList: true, subtree: true }),
    );
    location.hash = "/heads";
    await ticked;
  });
  await page.waitForFunction(
    () => JSON.parse(localStorage.progress).heads?.join() === "reading,corner",
  );
  // Chapter minimap (#6): right-side numbered list, no left outline, progress & overlap checks.
  const sections = outline("heads");
  assert.equal(await page.locator(".reader > aside .chapter-outline").count(), 0);
  assert.equal(await page.locator(".reader-rail .chapter-minimap").count(), 1);
  if (width === 1440) {
    const nums = await page.locator(".minimap-list .minimap-num").allInnerTexts();
    assert.deepEqual(
      nums,
      sections.map((_, i) => String(i + 1).padStart(2, "0")),
    );
    assert.equal(
      await page.locator('.minimap-list .minimap-link[title], .minimap-mark[title="Completed"]').count(),
      1,
    );
    const bounds = await page.evaluate(() => {
      const m = document.querySelector(".chapter-minimap").getBoundingClientRect();
      const n = document.querySelector(".atlas-inline-notes").getBoundingClientRect();
      return { mBottom: m.bottom, nTop: n.top };
    });
    assert(bounds.mBottom <= bounds.nTop + 1, "minimap overlaps notes");
    // Clicking an entry updates hash and aria-current.
    await page.locator(".minimap-link").nth(1).click();
    assert.equal(
      await page.evaluate(() => location.hash),
      "#/heads/" + sections[1],
    );
    await page
      .locator('.minimap-link[aria-current="location"]')
      .filter({ hasText: "02" })
      .waitFor();
    // Scrolling to the end highlights the last section.
    await page.evaluate(() => window.scrollTo(0, document.documentElement.scrollHeight));
    await settle(page);
    await page
      .locator('.minimap-link[aria-current="location"]')
      .filter({ hasText: String(sections.length).padStart(2, "0") })
      .waitFor();
    // Collapsing all sections still updates aria-current cleanly.
    await page.evaluate(() => {
      document.querySelectorAll("article section > details").forEach((d) => (d.open = false));
      window.scrollTo(0, 0);
    });
    await settle(page);
    await page
      .locator('.minimap-link[aria-current="location"]')
      .filter({ hasText: "01" })
      .waitFor();
    await page.evaluate(() => {
      document.querySelectorAll("article section > details").forEach((d) => (d.open = true));
    });
    // Long list of notes still does not overlap minimap at 1440 px.
    await page.evaluate(() => {
      const existing = JSON.parse(localStorage.notes ?? "[]");
      const extra = Array.from({ length: 18 }, (_, i) => ({
        id: "minimap-test-" + i,
        chapter: "heads",
        block: "corner",
        quote: "",
        text: "Synthetic long note #" + (i + 1) + " to check minimap/notes overlap.",
      }));
      localStorage.setItem("notes", JSON.stringify([...existing, ...extra]));
    });
    await page.reload();
    await page.locator(".minimap-mark[title='Has notes']").first().waitFor();
    const boundsAfter = await page.evaluate(() => {
      const m = document.querySelector(".chapter-minimap").getBoundingClientRect();
      const n = document.querySelector(".atlas-inline-notes").getBoundingClientRect();
      return { mBottom: m.bottom, nTop: n.top, overflow: document.body.scrollWidth > innerWidth };
    });
    assert(boundsAfter.mBottom <= boundsAfter.nTop + 1, "minimap overlaps long notes");
    assert(!boundsAfter.overflow, "overflow with long notes");
    // Clean up synthetic notes so subsequent checks see clean state.
    await page.evaluate(() => {
      const kept = JSON.parse(localStorage.notes ?? "[]").filter(
        (n) => !String(n.id).startsWith("minimap-test-"),
      );
      localStorage.setItem("notes", JSON.stringify(kept));
    });
    await page.reload();
    await page.locator("article section#corner").waitFor();
  } else {
    assert(await page.locator(".minimap-bar").isVisible());
    assert(await page.evaluate(() => document.body.scrollWidth <= innerWidth));
    await page.locator(".minimap-bar").click();
    assert.equal(await page.locator(".minimap-bar").getAttribute("aria-expanded"), "true");
    await page.keyboard.press("Escape");
    assert.equal(await page.locator(".minimap-bar").getAttribute("aria-expanded"), "false");
  }
  await page.getByLabel("Section complete").first().uncheck();

  // Ticks in quick succession are all kept, and a tick leaves the page alone.
  await page.evaluate(() => {
    const first = document.querySelector("article section");
    first.dataset.same = "yes";
    first.querySelector("details").open = false;
  });
  const ticks = page.getByLabel("Section complete");
  await page.evaluate(() =>
    document
      .querySelectorAll("article section > label input")
      .forEach((box, i) => i < 3 && box.click()),
  );
  for (const i of [0, 1, 2])
    await page.waitForFunction(
      (i) =>
        document.querySelectorAll("article section > label input")[i].checked,
      i,
    );
  assert.deepEqual(
    await page.evaluate(() => JSON.parse(localStorage.progress).heads),
    ["reading", ...outline("heads").slice(0, 3)],
  );
  assert.equal(await page.locator("section[data-same]").count(), 1);
  assert(
    !(await page
      .locator("section[data-same] > details")
      .evaluate((d) => d.open)),
  );
  await ticks.nth(1).uncheck();
  assert(await ticks.nth(0).isChecked());

  // Section links work inside a chapter, across chapters and after a reload.
  const target = outline("rope").at(-1);
  const top = () =>
    page.locator("section#" + target).evaluate((s) => {
      const end = document.documentElement.scrollHeight - innerHeight;
      const pad = parseFloat(getComputedStyle(document.documentElement).scrollPaddingTop) || 0;
      return Math.min(Math.abs(s.getBoundingClientRect().top - pad), end - scrollY);
    });
  await go(page, "rope/" + target);
  await settle(page);
  assert((await top()) < 60, "section link");
  assert.equal(await page.locator("article h1").innerText(), "RoPE");

  // The book comes back to the same place after a visit elsewhere and a restart.
  // Math fonts that load late reflow the text, and the browser then moves the
  // scroll position a little to keep the same passage in view.
  const near900 = async () =>
    Math.abs((await page.evaluate(() => scrollY)) - 900) < 60;
  await go(page, "moe");
  await page.evaluate(() => scrollTo(0, 900));
  await settle(page);
  await go(page, "masks");
  await settle(page);
  assert((await page.evaluate(() => scrollY)) < 5, "new chapter starts at top");
  await page.goBack();
  await page.locator("h1", { hasText: "Mixture of experts" }).waitFor();
  await settle(page);
  assert(await near900(), "position restored");
  await page.reload();
  await page.locator("article section").first().waitFor();
  await settle(page);
  assert(await near900(), "position restored");
  await page.goto("about:blank");
  await page.goto(base);
  await page.locator(".welcome-canvas").waitFor();
  await page.getByRole("link", { name: "Reading", exact: true }).click();
  await page.locator("h1", { hasText: "Mixture of experts" }).waitFor();
  await settle(page);
  assert(await near900(), "position restored via Reading tab");

  // Fast navigation ends on the last address.
  await page.evaluate(() => {
    location.hash = "/dpo";
    location.hash = "/grpo";
    location.hash = "/ppo";
  });
  await page.locator("h1", { hasText: "PPO" }).waitFor();
  await settle(page);
  assert.equal(await page.locator("article h1").innerText(), "PPO");

  // One configuration opens every chapter offline.
  if (width === 1440 && colorScheme === "light")
    for (const id of ids) {
      await go(page, id);
      await page.waitForFunction(
        (want) =>
          [...document.querySelectorAll("article section[id]")]
            .map((s) => s.id)
            .join() === want,
        outline(id).join(),
      );
    }

  // The chosen view survives a reload.
  await page.evaluate(() => (location.hash = "/map"));
  await page.getByRole("button", { name: "Show all chapters" }).click();
  await page.reload();
  await page.locator(".preview h2").waitFor();
  assert.equal(await pressed(page), "Show all chapters");
  assert.equal(await next.count(), 0);
  await page.context().close();
  console.log(width, colorScheme, "reader passed");
}

// Readers from before the new view keep the choice they had.
async function migrate(saved, label) {
  const page = await open();
  await page.addInitScript(
    (saved) => localStorage.setItem("tour", saved),
    saved,
  );
  await page.goto(base + "#/map");
  await page.locator(".preview h2").waitFor();
  assert.equal(await pressed(page), label);
  await page.context().close();
}

// A page left open across an update reloads once, then reports the problem.
async function missing(times, recovered) {
  const page = await open({ serviceWorkers: "block" });
  let failures = 0;
  await page.route(/assets\/dpo-/, (route) =>
    failures++ < times ? route.abort() : route.continue(),
  );
  await page.goto(base + "#/map");
  await page.locator(".preview h2").waitFor();
  await page.evaluate(() => (location.hash = "/dpo"));
  if (recovered) await page.locator("article section").first().waitFor();
  else await page.getByText("This chapter did not load").waitFor();
  await settle(page);
  assert.equal(failures, 2);
  await page.context().close();
}

// A phone with touch input, at the two common widths.
async function phone(width) {
  const page = await open({
    viewport: { width, height: 800 },
    hasTouch: true,
    isMobile: true,
  });
  await page.goto(base + "#/map");
  await page.locator(".preview h2").waitFor();
  // The outline scrolls with the page, and a tap shows the way into a chapter.
  assert.equal(
    await page
      .locator(".outline")
      .evaluate((o) => o.scrollHeight - o.clientHeight),
    0,
  );
  await page.locator('.outline [data-node="heads"]').tap();
  await page.locator(".node-detail a").tap();
  await page.locator("section#corner").waitFor();
  await page.locator(".minimap-bar").click();
  await page.locator(".minimap-list").waitFor({ state: "visible" });
  const small = await page.evaluate(() => {
    const targets =
      "header a, header button, header input, .minimap-bar, .minimap-link, .reader aside > a, article label, article section > details > summary";
    return [...document.querySelectorAll(targets)]
      .map((e) => [e.textContent, e.getBoundingClientRect().height])
      .filter(([, height]) => height < 40);
  });
  assert.deepEqual(small, []);
  await page.locator(".minimap-bar").click();
  await page.locator(".minimap-list").waitFor({ state: "hidden" });
  const reference = page.locator("article .xref").first();
  await reference.locator("button").scrollIntoViewIfNeeded();
  await reference.locator("button").tap();
  await settle(page);
  assert(await reference.locator(".hint").isVisible(), "hint after a tap");
  await reference.locator("button").tap();
  await reference.locator(".hint").waitFor({ state: "hidden" });

  // Touch selection changes the selection without a mouseup.
  await page
    .locator("article section p")
    .first()
    .evaluate((p) => {
      p.scrollIntoView({ block: "center" });
      const walker = document.createTreeWalker(p, NodeFilter.SHOW_TEXT);
      let node;
      while ((node = walker.nextNode())) {
        if (
          !node.parentElement?.closest("button") &&
          node.textContent.trim().length >= 18
        ) {
          break;
        }
      }
      if (!node) throw new Error("No selectable text node in first paragraph");
      const start = node.textContent.search(/\S/);
      getSelection().setBaseAndExtent(node, start, node, start + 18);
    });
  const button = page.getByText("Note on selection");
  await button.waitFor();
  await page.evaluate(() => getSelection().removeAllRanges());
  const before = await page.evaluate(() => scrollY);
  await button.tap();
  await page.locator(".atlas-note-sheet textarea").fill("From a phone");
  await page.screenshot({ path: ".test-output/sheet-" + width + ".png" });
  await page.getByText("Save note").tap();
  await page.waitForFunction(
    () => CSS.highlights.get("atlas-note-quotes")?.size === 1,
  );
  assert.equal(await page.evaluate(() => scrollY), before);

  await page.evaluate(() => (location.hash = "/notation"));
  await page.locator("article.page td .katex").first().waitFor();
  assert.equal(await page.locator(".katex-error").count(), 0);
  assert(await page.evaluate(() => document.body.scrollWidth <= innerWidth));
  await page.evaluate(() => (location.hash = "/glossary"));
  await page.locator(".glossary-card").first().waitFor();
  assert((await page.locator(".glossary-card").count()) >= 10);
  assert.equal(await page.locator(".glossary-draft").count(), 0);
  assert(await page.evaluate(() => document.body.scrollWidth <= innerWidth));
  for (const [id, status] of [
    ["projections", "planned"],
    ["batchnorm", "researched"],
    ["variance", "published"],
    ["kernels", "done"],
  ]) {
    await page.evaluate((id) => (location.hash = "/" + id), id);
    await page.locator(`article .status-badge.status-${status}`).waitFor();
    assert.equal(await page.locator("article .chapter-meta-row .status-badge").count(), 1);
    assert.equal(await page.locator(".planned-callout").count(), Number(status === "planned" || status === "researched"));
    assert(await page.evaluate(() => document.body.scrollWidth <= innerWidth));
  }
  await page.evaluate(() => (location.hash = "/bibliography"));
  await page.locator(".bib-entry").first().waitFor();
  assert(await page.evaluate(() => document.body.scrollWidth <= innerWidth));
  await page.context().close();
  console.log(width, "phone passed");
}

try {
  await Promise.all([
    phone(390),
    phone(360),
    ...[1440, 390].flatMap((width) =>
      ["light", "dark"].map((theme) => read(width, theme)),
    ),
    migrate("true", "Follow TinyCLIP tour"),
    migrate("false", "Show all chapters"),
    missing(1, true),
    missing(9, false),
  ]);
  assert.deepEqual(errors, []);
} finally {
  await browser.close();
  await app.close();
}
