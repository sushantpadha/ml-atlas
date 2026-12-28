DRAFTED (needs Astra verification): Tier standard.

Sources opened: Bishop sections 1.2.5 and 3.1.4, read in the PDF. Web notes on section 3.4.1 of The Elements of Statistical Learning, through a web fetch tool. Dive into Deep Learning section 3.7, read as markdown from the book's repository.

Checks run on CPU: `python3 checks/ridge.py` passed. `npm run check` passed.

Checks unavailable: `npm run browser`. It needs Chrome, which this machine lacks. A separate script loaded the page in headless Chromium at 390 px in the dark theme and 1440 px in the light theme. It found no page overflow, equation error or clipped figure label.

Double-check:

- The book The Elements of Statistical Learning itself could not be opened. The singular value form comes from third-party notes on it and is also derived in the chapter and checked numerically.
- Bishop writes the penalty with a factor of one half on both terms, so his penalty equals the one used here. The loss here is a sum and not a mean over examples. In the decay section, the gradient of L is the gradient of that sum.
- The section number 3.7 for weight decay follows the order of files in the repository.
