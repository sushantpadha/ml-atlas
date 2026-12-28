DRAFTED (needs Astra verification): Tier short.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: DeepSeek-V2 sections 2.1 and 3.1.2 and Table 1.

Checks run: python3 checks/mla.py passed, npm run check passed.

Partly checked: a script opened the page in headless Chromium at 390 px (dark) and 1440 px (light) and found no page overflow, equation error or clipped figure label.

Checks not run: npm run browser, left to local testing. It needs Chrome, which this machine lacks. The figure is a two column table.

Double-check:

- Single-chapter review requested by docs/WORK.md.
- The chapter leaves out query compression (1536 features) and the scale factor over the joined content and position widths. Decide whether a short chapter should mention them.
- The statement that the position key is shared by all heads follows from the cache term of 64 per layer. The query side has one rotary part per head.
