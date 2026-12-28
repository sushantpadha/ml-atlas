DRAFTED (needs Astra verification): Tier standard.

Sources opened: Bishop sections 1.5.4 and 4.2, read in the PDF. Ng and Jordan and the CS229 notes section 4.1.3, through a web fetch tool.

Checks run on CPU: `python3 checks/discriminative-generative.py` passed. `npm run check` passed.

Checks unavailable: `npm run browser`. It needs Chrome, which this machine lacks. A separate script loaded the page in headless Chromium at 390 px in the dark theme and 1440 px in the light theme. It found no page overflow, equation error or clipped figure label.

Double-check:

- The race uses a fixed random seed. If another PyTorch version draws other numbers, the figure strings no longer match and the script fails on purpose. Rerun it and paste the new paths.
- The logistic model in the race has a tiny penalty of 0.01, needed because small training sets can be separable. The chapter does not mention it.
- Ng and Jordan prove the logarithmic rate for the error only under extra conditions (theorem 4 and corollary 6). The chapter says can approach.
