DRAFTED (needs Astra verification): Tier full.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Vaswani et al. section 3.2.2, Michel et al. abstract and tables 2, 3 and 5.

Checks run: python3 checks/heads.py passed, npm run check passed.

Partly checked: a script opened the page in headless Chromium at 390 px (dark) and 1440 px (light) and found no page overflow, equation error or clipped figure label.

Checks not run: npm run browser, left to local testing. It needs Chrome, which this machine lacks. The figure is static and needs a look at 390 px and 1440 px in both themes.

Double-check:

- A0 protection. The chapter gives a shape outline and the split alone, with no runnable multi-head layer in the page or the script. Decide whether the outline already says too much.
- Michel et al. reports a drop of 13.56 BLEU for the last encoder-decoder attention layer on newstest2013 and 18.89 on newstest2014. The text says "more than 13".
- The square marker in the figure sits near the dashed line. Check the labels on a phone.
