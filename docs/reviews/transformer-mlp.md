DRAFTED (needs Astra verification): Tier full.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Vaswani et al. section 3.3, Geva et al. abstract and equation 1, Hendrycks and Gimpel definition of GELU.

Checks run: python3 checks/transformer-mlp.py passed, npm run check passed.

Partly checked: a script opened the page in headless Chromium at 390 px (dark) and 1440 px (light) and found no page overflow, equation error or clipped figure label.

Checks not run: npm run browser, left to local testing. It needs Chrome, which this machine lacks. The figure is static and needs a look at 390 px and 1440 px in both themes.

Double-check:

- The kernel size one remark is in section 3.3 of the paper from general knowledge. The fetched excerpt did not quote it. The script checks the equality numerically.
- The crossover N = 2d counts multiplications in the projections, scores and blend, with no softmax cost and no causal saving.
- Notation. The chapter introduces d_ff, which is not on the notation page.
- The answer about a stack of attention layers alone is an argument, not a cited result.
