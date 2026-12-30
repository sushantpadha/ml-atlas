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
      async function captureChapter(id, figure) {
        await page.evaluate(() => {
          document
            .querySelectorAll("article details")
            .forEach((d) => (d.open = true));
          if (document.activeElement instanceof HTMLElement)
            document.activeElement.blur();
        });
        await page.evaluate(() => document.fonts.ready);
        await page
          .locator(figure)
          .evaluate((n) => n.scrollIntoView({ block: "center" }));
        await page.screenshot({
          path: ".test-output/" + id + "-" + width + theme + ".png",
        });
        writeFileSync(
          ".test-output/" + id + ".txt",
          await page.locator(".reader>article").innerText(),
        );
        assert.equal(await page.locator(".katex-error").count(), 0);
        assert.equal(
          await page.locator("article details:not(:has(> summary))").count(),
          0,
          id + " has a question the browser hides behind the word Details",
        );
        assert(
          await page.evaluate(() => {
            const small = document.querySelector("article .katex .size3");
            return (
              !small ||
              parseFloat(getComputedStyle(small).fontSize) <
                parseFloat(getComputedStyle(small.closest(".katex")).fontSize)
            );
          }),
          id + " has full-size subscripts, so the KaTeX CSS and markup differ",
        );
        assert(
          await page.evaluate(() => document.body.scrollWidth <= innerWidth),
          id + " overflow",
        );
      }
      page.on("pageerror", (e) => {
        console.log(e.message);
        errors.push(e.message);
      });
      const base = app.resolvedUrls.local[0];
      await page.goto(base + "#/map");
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
      await page
        .locator("figure")
        .getByText("99.97%", { exact: true })
        .waitFor();
      // Code starts visible in a block that the reader can fold.
      const code = page
        .locator('article details:has(> summary:text-is("Code"))')
        .first();
      assert(await code.locator("pre").isVisible());
      await code.locator(":scope > summary").click();
      assert(await code.locator("pre").isHidden());
      await code.locator(":scope > summary").click();
      assert(await code.locator("pre").isVisible());
      await page.evaluate(() => {
        window.scrollTo(0, 0);
        document
          .querySelectorAll("article details")
          .forEach((d) => (d.open = true));
      });
      await page.evaluate(() => document.fonts.ready);
      await page.screenshot({
        path: ".test-output/scaling-" + width + theme + ".png",
      });
      writeFileSync(
        ".test-output/scaling.txt",
        await page.locator(".reader>article").innerText(),
      );
      assert.equal(await page.locator(".katex-error").count(), 0);
      assert(
        await page.evaluate(() => document.body.scrollWidth <= innerWidth),
      );
      await page.getByLabel("Section complete").first().check();
      await page
        .locator("article section p")
        .first()
        .evaluate((p) => {
          const r = document.createRange();
          r.setStart(p.firstChild, 0);
          r.setEnd(p.firstChild, 18);
          const s = getSelection();
          s.removeAllRanges();
          s.addRange(r);
          p.dispatchEvent(new MouseEvent("mouseup", { bubbles: true }));
        });
      await page.getByText("Note on selection").click();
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
      await page.goto(base + "#/scaling");
      await page.locator("article section").first().waitFor();
      assert(await page.getByLabel("Section complete").first().isChecked());
      await page.waitForFunction(
        () => CSS.highlights.get("atlas-note-quotes")?.size === 1,
      );
      await page.goto(base + "#/t-squared");
      const rows = page.locator("article table tbody tr");
      await rows.first().waitFor();
      assert.equal(await rows.count(), 4);
      assert.equal(await rows.last().locator("td").last().innerText(), "0.803");
      await page.goto(base + "#/online-softmax");
      await page.getByText("Add score 4").click();
      await page
        .locator("figure")
        .getByText("84.38%", { exact: true })
        .waitFor();
      await page.getByLabel("Rescale the old tile").uncheck();
      assert.equal(
        await page
          .locator("figure")
          .getByText("42.23%", { exact: true })
          .count(),
        2,
      );
      await page.getByLabel("Rescale the old tile").check();
      await page.evaluate(() => {
        document
          .querySelectorAll("article details")
          .forEach((d) => (d.open = true));
      });
      assert.equal(await page.locator(".reader>article").count(), 1);
      await page.locator("section#mass figure").scrollIntoViewIfNeeded();
      await page.screenshot({
        path: ".test-output/online-softmax-" + width + theme + ".png",
      });
      writeFileSync(
        ".test-output/online-softmax.txt",
        await page.locator(".reader>article").innerText(),
      );
      assert(
        await page.evaluate(() => document.body.scrollWidth <= innerWidth),
      );
      await page.goto(base + "#/tour");
      await page.locator("h1", { hasText: "A tour of TinyCLIP" }).waitFor();
      const prompt = page.locator(".prediction");
      assert.equal(await prompt.locator("details").getAttribute("open"), null);
      await prompt.locator("summary").click();
      assert(await prompt.locator("details p").isVisible());
      assert.equal(await page.locator(".recall li").count(), 2);
      await prompt.evaluate((p) => p.scrollIntoView({ block: "center" }));
      await page.screenshot({
        path: ".test-output/predict-" + width + theme + ".png",
      });
      await page.getByText("Read column").click();
      await page.locator(".pairs select").selectOption("2");
      await page.locator(".pairs [aria-live]").getByText(/55.4%/).waitFor();
      await page.getByText("Read row").click();
      await page.locator(".pairs [aria-live]").getByText(/46.8%/).waitFor();
      await page.locator(".pairs select").selectOption("0");
      await captureChapter("tour", ".pairs");
      await page.getByLabel("Mark chapter read").check();
      await page
        .getByRole("navigation", { name: "Primary" })
        .getByRole("link", { name: "Map", exact: true })
        .click();
      await page.getByText("Follow TinyCLIP tour").click();
      assert.equal(
        await page.getByText("Continue", { exact: true }).getAttribute("href"),
        "#/shapes",
      );
      await page.getByText("Continue", { exact: true }).click();
      await page
        .locator(".axes output")
        .getByText(/36, 47/)
        .waitFor();
      await page.getByRole("button", { name: "Example 0 token 2" }).click();
      await page
        .locator(".axes output")
        .getByText(/14, 25/)
        .waitFor();
      await page.getByRole("button", { name: "Example 1 token 0" }).click();
      await page.getByText("Per token", { exact: true }).click();
      await page
        .locator(".axes output")
        .getByText(/16, 27/)
        .waitFor();
      await captureChapter("shapes", ".axes");
      await page
        .getByRole("searchbox", { name: "Search", exact: true })
        .fill("pulling away");
      await page
        .locator(".matches a")
        .filter({ hasText: "A tour of TinyCLIP" })
        .click();
      await page.locator(".pairs").waitFor();
      assert(await page.getByLabel("Mark chapter read").isChecked());
      await page.goto(base + "#/dot");
      await page.locator("figure output").getByText(/1.20/).waitFor();
      await page.getByRole("slider").press("Home");
      await page.locator("figure output").getByText(/0.30/).waitFor();
      await page.getByRole("slider").press("End");
      await page.locator("figure output").getByText(/1.50/).waitFor();
      await captureChapter("dot", "figure");
      await page.goto(base + "#/matmul");
      await page
        .getByRole("button", { name: "Row 1 column 1 equals 0" })
        .click();
      await page.getByRole("button", { name: "Compare tokens" }).click();
      await page
        .getByRole("button", { name: "Row 1 column 2 equals -1" })
        .click();
      await page.locator(".product output").getByText(/= -1/).waitFor();
      await captureChapter("matmul", ".product");
      await page.goto(base + "#/gradients");
      await page
        .locator(".contours output")
        .getByText(/4.1875/)
        .waitFor();
      await page.getByRole("slider").press("End");
      await page
        .locator(".contours output")
        .getByText(/Actual loss 9/)
        .waitFor();
      await captureChapter("gradients", ".contours");
      await page.close();
      console.log(width, theme, "passed");
    }
  assert.deepEqual(errors, []);
} finally {
  await browser.close();
  await app.close();
}
