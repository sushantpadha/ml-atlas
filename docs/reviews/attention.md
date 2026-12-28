DRAFTED (needs Astra verification): Tier full.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Vaswani et al. section 3.2, Bahdanau et al. abstract and section 3.1, Dive into Deep Learning attention pooling page.

Checks run: python3 checks/attention.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure is static and needs a look at 390 px and 1440 px in both themes.

Double-check:

- The date "1960s" for Nadaraya-Watson is general knowledge (both papers are from 1964). No source was opened for it.
- The chapter uses unscaled scores on purpose because the scaling chapter depends on this one.
- The Gaussian kernel identity needs keys of equal length. The text says so.
- The prediction answer (1.65, 0.64) is asserted in the script.
