DRAFTED (needs Astra verification): Tier standard.

Sources opened: Bishop section 3.2, read in the PDF. Dive into Deep Learning section 3.6, read as markdown from the book's repository.

Checks run on CPU: `python3 checks/bias-variance-tradeoff.py` passed. `npm run check` passed.

Checks unavailable: `npm run browser`. It needs Chrome, which this machine lacks. A separate script loaded the page in headless Chromium at 390 px in the dark theme and 1440 px in the light theme. It found no page overflow, equation error or clipped figure label.

Double-check:

- The darts analogy claims equal average squared distance for both players. That is an assumption of the picture.
- The figure leaves out the noise term of 0.16. The caption names the sum of bias and variance only.
- The statement about policy gradient engineering is a summary of the linked chapter.
