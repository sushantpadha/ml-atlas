DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Su et al. sections 3.2 to 3.4 (equations 11 to 16 and 34).

Checks run: python3 checks/rope.py passed, npm run check passed.

Partly checked: a script opened the page in headless Chromium at 390 px (dark) and 1440 px (light) and found no page overflow, equation error or clipped figure label.

Checks not run: npm run browser, left to local testing. It needs Chrome, which this machine lacks. The figure is static and needs a look at 390 px and 1440 px in both themes.

Double-check:

- Single-chapter review requested by docs/WORK.md. Please check the sign convention. We use column vectors and get R((n-m) theta), as in equation 16 of the paper.
- Index convention. The paper starts i at 1 in section 3.2 with exponent -2(i-1)/d. We start at 0 with -2i/d_h, which gives the same speeds.
- "Long context methods often adjust these speeds" has no citation yet. It belongs to the long-context chapter.
- The decay claim is worded as "the paper shows this". The paper gives a bound and a plot.
- The figure uses arc marks near the labels. Check overlap of the 60 degree labels.
