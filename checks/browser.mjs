import { chromium } from "playwright-core";
import { preview } from "vite";
import { strict as assert } from "node:assert";
import { mkdirSync, writeFileSync } from "node:fs";
mkdirSync(".test-output", { recursive: true });
const app = await preview({
  preview: { host: "127.0.0.1", port: 0, open: false },
});
const browser = await chromium.launch({ channel: "chrome" });
const errors = [];
try {
  for (const width of [1440, 390])
    for (const theme of ["light", "dark"]) {
      const page = await browser.newPage({
        viewport: { width, height: width === 390 ? 844 : 960 },
        colorScheme: theme,
      });
      page.setDefaultTimeout(5000);
      page.on("pageerror", (e) => errors.push(e.message));
      const base = app.resolvedUrls.local[0];
      await page.goto(base);
      await page.locator(".preview h2").waitFor();
      await page.evaluate(() => document.fonts.ready);
      await page.screenshot({
        path: ".test-output/map-" + width + theme + ".png",
      });
      await page.evaluate(async () => {
        await navigator.serviceWorker.ready;
      });
      await page.waitForFunction(
        () => navigator.serviceWorker.controller?.state === "activated",
      );
      page.on("requestfailed", (r) => console.log(r.url(), r.failure()));
      await page.context().setOffline(true);
      await page.reload();
      await page.locator(".preview h2").waitFor();
      await page.locator(".primary").click();
      await page.locator(".reader h1").waitFor();
      await page.getByText("Chapter note", { exact: true }).click();
      await page.locator("textarea").fill("Compare $d_h$ with **model width**");
      await page.getByText("Save note").click();
      await page.reload();
      await page.locator(".atlas-note-body strong").waitFor();
      await page.getByRole("link", { name: "Notes", exact: true }).click();
      const download = page.waitForEvent("download");
      await page.getByText("Export JSON backup").click();
      const backup = await (await download).path();
      await page.evaluate(() => localStorage.clear());
      await page.reload();
      await page.locator("input[type=file]").setInputFiles(backup);
      await page.locator(".atlas-note-body strong").waitFor();
      assert.equal(
        await page.evaluate(() => JSON.parse(localStorage.notes).length),
        1,
      );
      await page.close();
      console.log(width, theme, "passed");
    }
  assert.deepEqual(errors, []);
} finally {
  await browser.close();
  await app.close();
}
