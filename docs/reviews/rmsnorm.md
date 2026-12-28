DRAFTED (needs Astra verification): Tier short.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Zhang and Sennrich abstract and section 4, LLaMA section 2.2.

Checks run: python3 checks/rmsnorm.py passed, npm run check passed.

Partly checked: a script opened the page in headless Chromium at 390 px (dark) and 1440 px (light) and found no page overflow, equation error or clipped figure label.

Checks not run: npm run browser, left to local testing. It needs Chrome, which this machine lacks. The figure is a table with three wide columns. Check it at 390 px.

Double-check:

- "With comparable quality" summarises the abstract. The fetched quotes did not include that clause.
- The answer about removing the norm says scores grow with the square of the stream size, since query and key both scale with it.
