DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Tulu 3 on RLVR data and results, Baker et al. abstract, examples and results, DeepSeek-R1 on rewards.

Checks run: python3 checks/rlvr.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure has two computed curves with labels above them. Check the label at the top edge at 390 px.

Double-check:

- The Tulu 3 gain compares the model before and after the RLVR stage.
- The habits of filtering by difficulty and refreshing the set have no citation. They follow from the figure.
- The 700 samples solve 1 minus 0.999 to the power G equals one half, which gives 693.
- Baker et al. describe the hacks as exit(0) and raising SkipTest. The recall figures are for these two.
- The section number for Tulu 3 needs a check against the PDF.
