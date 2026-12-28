DRAFTED (needs Astra verification): Tier short.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Jamba sections 1, 3 and 6 and Tables 1, 6 and 8, Nemotron-H abstract, section 2.1 and Table 1.

Checks run: python3 checks/hybrids.py passed, npm run check passed.

Partly checked: a script opened the page in headless Chromium at 390 px (dark) and 1440 px (light) and found no page overflow, equation error or clipped figure label.

Checks not run: npm run browser, left to local testing. It needs Chrome, which this machine lacks. The figure is a table with a wide last column. Check it at 390 px.

Double-check:

- The estimate matches the table for all three models. The key and value head counts for LLaMA-2 7B (32) and Jamba (8 across 4 attention layers) are assumptions that make it match. Jamba section 5.2.1 confirms 4 attention layers. The paper does not state its key and value head count.
- The state size of 7 MiB in the script uses assumed Mamba settings and does not appear in the chapter.
- The Jamba paper uses GB for what our formula gives in GiB.
