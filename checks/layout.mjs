import { chromium } from "playwright-core";
import { preview } from "vite";
import assert from "node:assert/strict";
const app = await preview({ preview: { port: 0, host: "127.0.0.1" } });
const browser = await chromium.launch({ channel: "chrome" });
try {
  const page = await browser.newPage({
    viewport: { width: 1440, height: 960 },
  });
  await page.goto(app.resolvedUrls.local[0] + "#/map");
  await page.locator(".node").first().waitFor();
  await page.evaluate(() => document.fonts.ready);
  const current = page.locator(".canvas .label[aria-current=true]");
  await current.press("ArrowLeft");
  await page.locator('.canvas .label[data-node="attention"][aria-current=true]').waitFor();
  await current.press("ArrowRight");
  await page.locator('.canvas .label[data-node="scaling"][aria-current=true]').waitFor();
  await page.getByText("Follow TinyCLIP tour").click();
  assert(
    page.url().includes("view=tour"),
    "Map tour view should be stored in URL",
  );
  await page.getByText("Show all chapters").click();
  await page.locator(".preview .xref a").first().focus();
  assert(await page.locator(".preview .hint").first().isVisible());
  await page.keyboard.press("Escape");
  assert(await page.locator(".preview .hint").first().isHidden());
  const collisions = [];
  let total = 0;
  for (const part of await page.locator(".parts button").all()) {
    await part.click();
    await page.waitForFunction(
      (el) => el.getAttribute("aria-pressed") === "true",
      await part.elementHandle(),
    );
    const boxes = await page.locator(".node").evaluateAll((nodes) =>
      nodes.map((n) => ({
        ...n.getBoundingClientRect().toJSON(),
        title: n.innerText.slice(0, 26),
      })),
    );
    total += boxes.length;
    for (const a of boxes)
      for (const b of boxes)
        if (
          a !== b &&
          a.left < b.right &&
          a.right > b.left &&
          a.top < b.bottom &&
          a.bottom > b.top
        )
          collisions.push([a.title, b.title]);
  }
  console.log("Chapters", total, "chapters");
  assert.equal(total, 241);
  assert.deepEqual(collisions, []);
} finally {
  await browser.close();
  await app.close();
}
