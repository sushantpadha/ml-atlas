DRAFTED (needs Astra verification): Tier standard.

Sources opened: CS229 notes sections 4.2 and 4.2.1, through a web fetch tool. Bishop section 4.2.3, read in the PDF.

Checks run on CPU: `python3 checks/naive-bayes.py` passed. `npm run check` passed.

Checks unavailable: `npm run browser`. It needs Chrome, which this machine lacks. A separate script loaded the page in headless Chromium at 390 px in the dark theme and 1440 px in the light theme. It found no page overflow, equation error or clipped figure label.

Double-check:

- The word counts are invented.
- The statement that the ranking is often still useful is common experience and has no citation in the chapter. Ng and Jordan report good results on several datasets.
- In GPT repeated evidence costs nothing in the sense that the conditional factor absorbs it. Check that the comparison is clear.
