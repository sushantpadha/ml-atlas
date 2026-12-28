DRAFTED (needs Astra verification): Tier full.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Dosovitskiy et al. section 3.1 (patch reshape, N = HW/P^2), GPT-2 section 2.2 (byte-level base vocabulary of 256).

Checks run: python3 checks/tokens.py passed, npm run check passed.

Partly checked: a script opened the page in headless Chromium at 390 px (dark) and 1440 px (light) and found no page overflow, equation error or clipped figure label.

Checks not run: npm run browser, left to local testing. It needs Chrome, which this machine lacks. The figure is a new inline SVG and needs a look at 390 px and 1440 px in both themes.

Double-check:

- The prediction answer. It says that adding "ferry" to the list leaves "ferries" cut as "ferr" plus "ies" and that the two words then share no piece.
- The piece row of the table drops spaces while the character row counts them. The caption says so.
- The claim of about 2.5 billion pixel scores is 224^4, per head and per layer.
