DRAFTED (needs Astra verification): Tier standard.

Sources opened: Weinberger and Saul section 3 and Schroff et al. sections 3 and 5, through a web fetch tool.

Checks run on CPU: `python3 checks/metric-learning.py` passed. `npm run check` passed.

Checks unavailable: `npm run browser`. It needs Chrome, which this machine lacks. A separate script loaded the page in headless Chromium at 390 px in the dark theme and 1440 px in the light theme. It found no page overflow, equation error or clipped figure label.

Double-check:

- The LFW figure of 99.63 percent used extra face alignment. Without it the paper reports 98.87 percent.
- The remark on the size of the margin follows a statement in Weinberger and Saul that a margin c only rescales the solution.
- The warning about hard triplets follows the FaceNet paper from memory of its section 3.2. The fetched quotes cover the semi-hard rule and not the collapse.
