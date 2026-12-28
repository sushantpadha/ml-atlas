DRAFTED (needs Astra verification): Tier short.

Sources opened: Bishop section 4.2.1, read in the PDF. CS229 notes section 4.1.3, through a web fetch tool.

Checks run on CPU: `python3 checks/gda.py` passed. `npm run check` passed.

Checks unavailable: `npm run browser`. It needs Chrome, which this machine lacks. A separate script loaded the page in headless Chromium at 390 px in the dark theme and 1440 px in the light theme. It found no page overflow, equation error or clipped figure label.

Double-check:

- The outlier claim is checked on one invented sample of eight points.
- The statement about zero-shot classification maps class averages to encoded sentences. The scores have the same form and the rows have a different origin.
