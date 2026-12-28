DRAFTED (needs Astra verification): Tier full.

Sources opened: Bishop section 4.3.2, read in the PDF. CS229 notes section 2.1, through a web fetch tool.

Checks run on CPU: `python3 checks/logistic.py` passed. `npm run check` passed.

Checks unavailable: `npm run browser`. It needs Chrome, which this machine lacks. A separate script loaded the page in headless Chromium at 390 px in the dark theme and 1440 px in the light theme. It found no page overflow, equation error or clipped figure label.

Double-check:

- The claim that one more step hardly matters at force 8 is computed from the fitted curve (a change below 0.005).
- The log loss with a single score and a yes or no answer pushes with at most 1 on the score. The push on a weight is multiplied by the feature, so a feature with a large value can still move the weights a lot. The chapter speaks of the score.
- The straight line leaves the figure before force 8. Its value there is given in the text.
