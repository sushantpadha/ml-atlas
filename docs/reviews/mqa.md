DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Shazeer sections 2.4.1, 3, 3.1, 4.2 and 4.3.

Checks run: python3 checks/mqa.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure is a table with four columns. Check it at 390 px.

Double-check:

- The paper calls its test result better than the baseline in one setting (28.5 BLEU with beam 4). The chapter reports only "slightly worse on the development data". Check that split in section 4.2.
- The 46 and 3.8 microsecond figures refer to different decoder variants in Table 2. Confirm that they are the plain baseline and the multi-query decoder.
- The traffic formulas are orders of growth. The text says so.
