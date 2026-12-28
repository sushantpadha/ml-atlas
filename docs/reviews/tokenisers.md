DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: SentencePiece paper, Kudo subword regularisation paper, GPT-2 section 2.2, CLIP section 2.4.

Checks run: python3 checks/tokenisers.py passed, npm run check passed.

Partly checked: a script opened the page in headless Chromium at 390 px (dark) and 1440 px (light) and found no page overflow, equation error or clipped figure label.

Checks not run: npm run browser, left to local testing. It needs Chrome, which this machine lacks. The figure is a table with a wide middle column. Check it at 390 px.

Double-check:

- The list of failures (leading spaces, uneven number cuts, trailing space in a prompt) is common knowledge without a citation.
- The chapter asks the reader to count the letter r in "ferry". The script confirms two.
