DRAFTED (needs Astra verification): Tier standard.

Sources opened: Bishop section 2.5.2, read in the PDF. The abstract of Cover and Hart and Khandelwal et al. sections 2 to 4, through a web fetch tool.

Checks run on CPU: `python3 checks/nearest-neighbours.py` passed. `npm run check` passed.

Checks unavailable: `npm run browser`. It needs Chrome, which this machine lacks. A separate script loaded the page in headless Chromium at 390 px in the dark theme and 1440 px in the light theme. It found no page overflow, equation error or clipped figure label.

Double-check:

- The sentence on half of the information paraphrases the Cover and Hart abstract.
- The paper on language models calls its entries tokens. The chapter says words.
- The paper appeared on arXiv in 2019 and at ICLR in 2020. The source entry gives 2020.
- The use of neighbours as an exam for embeddings is common practice without a citation here.
