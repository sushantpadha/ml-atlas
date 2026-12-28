DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Shazeer sections 2.4.1, 3, 3.1, 4.2 and 4.3.

Checks run: python3 checks/mqa.py passed, npm run check passed.

Partly checked: a script opened the page in headless Chromium at 390 px (dark) and 1440 px (light) and found no page overflow, equation error or clipped figure label.

Checks not run: npm run browser, left to local testing. It needs Chrome, which this machine lacks. The figure is a table with four columns. Check it at 390 px.

Double-check:

- The paper calls its test result better than the baseline in one setting (28.5 BLEU with beam 4). The chapter reports only "slightly worse on the development data". Check that split in section 4.2.
- The 46 and 3.8 microsecond figures refer to different decoder variants in Table 2. They are the plain multi-head and multi-query rows. The multi-query model also uses a wider MLP (5440 against 4096).
- The traffic formulas are orders of growth. The text says so.
