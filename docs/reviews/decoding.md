DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Wu et al. beam search section, Holtzman et al. abstract and section 4.3.

Checks run: python3 checks/decoding.py passed, npm run check passed.

Partly checked: a script opened the page in headless Chromium at 390 px (dark) and 1440 px (light) and found no page overflow, equation error or clipped figure label.

Checks not run: npm run browser, left to local testing. It needs Chrome, which this machine lacks. The figure is static and needs a look at 390 px and 1440 px in both themes.

Double-check:

- The section number for the Google paper. The chapter says section 7. The fetched text gave the content without its number.
- The chapter mentions the KV cache in one line, ahead of its own chapter in Part 7.
- "An empty answer may even come first" is a consequence of the score, not a cited result.
