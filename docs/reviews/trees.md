DRAFTED (needs Astra verification): Tier standard.

Sources opened: Bishop section 14.4, read in the PDF. Grinsztajn et al. sections 3 to 5, through a web fetch tool.

Checks run on CPU: `python3 checks/trees.py` passed. `npm run check` passed.

Checks unavailable: `npm run browser`. It needs Chrome, which this machine lacks. A separate script loaded the page in headless Chromium at 390 px in the dark theme and 1440 px in the light theme. It found no page overflow, equation error or clipped figure label.

Double-check:

- Equation numbers 14.31 and 14.33 in the plan should be compared with the book.
- Grinsztajn et al. also tested 50000 rows and report that the gap tends to shrink. The chapter does not say so.
- The remark on random forests is general knowledge. No source was opened for it.
