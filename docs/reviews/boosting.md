DRAFTED (needs Astra verification): Tier standard.

Sources opened: Friedman sections 3 to 5 and Chen and Guestrin sections 1 and 2, through a web fetch tool. The start of Bishop section 14.3 was seen in the PDF.

Checks run on CPU: `python3 checks/boosting.py` passed. `npm run check` passed.

Checks unavailable: `npm run browser`. It needs Chrome, which this machine lacks. A separate script loaded the page in headless Chromium at 390 px in the dark theme and 1440 px in the light theme. It found no page overflow, equation error or clipped figure label.

Double-check:

- The curves come from one simulated training set with a fixed seed.
- The minimum with small steps is only slightly lower than with full steps (about 0.184 against 0.189). The text says a little lower.
- The statement that more trees never make a random forest systematically worse is standard and has no citation here.
- The thick curve starts above the plotted range, so it begins at the top edge near ten stumps.
