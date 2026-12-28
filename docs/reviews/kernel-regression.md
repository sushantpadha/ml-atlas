DRAFTED (needs Astra verification): Tier full.

Sources opened: Bishop section 6.3.1, read in the PDF. It cites Nadaraya (1964) and Watson (1964). Dive into Deep Learning section 11.2, read as markdown from the book's repository.

Checks run on CPU: `python3 checks/kernel-regression.py` passed. `npm run check` passed.

Checks unavailable: `npm run browser`. It needs Chrome, which this machine lacks. A separate script loaded the page in headless Chromium at 390 px in the dark theme and 1440 px in the light theme. It found no page overflow, equation error or clipped figure label.

Double-check:

- The learned width settles near 0.65 and the table lists 0.6 as its best entry. Both are correct, since the table has four widths only.
- The sentence that the best width shrinks with more data is a standard result. No source was opened for it.
- The travel times and soundings are invented or simulated.
- The attention chapter says 1960s for this method. This chapter gives 1964, as cited by Bishop.
