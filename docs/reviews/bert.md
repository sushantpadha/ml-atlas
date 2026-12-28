DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Devlin et al. sections 3 and 3.1 and the model size line.

Checks run: python3 checks/bert.py passed, npm run check passed.

Partly checked: a script opened the page in headless Chromium at 390 px (dark) and 1440 px (light) and found no page overflow, equation error or clipped figure label.

Checks not run: npm run browser, left to local testing. It needs Chrome, which this machine lacks. The figure is a table with four columns. Check its width at 390 px.

Double-check:

- The reason given for the unchanged ten percent is our explanation. Compare it with the paper's wording and its appendix ablation.
- The size estimate reaches 107.9 million before positions, norms, biases and the pooling layer. The paper says 110M.
- The answer on masking 80 percent is reasoning, not a cited experiment.
