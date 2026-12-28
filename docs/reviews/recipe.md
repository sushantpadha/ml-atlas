DRAFTED (needs Astra verification): Tier full.

Sources opened: Bishop sections 1.1, 1.2.5 and 1.5.5, read in the PDF. Dive into Deep Learning section 3.1, read as markdown from the book's repository. The GPT-2 vocabulary size was opened for the embeddings chapter.

Checks run on CPU: `python3 checks/recipe.py` passed. `npm run check` passed.

Checks unavailable: `npm run browser`. It needs Chrome, which this machine lacks. A separate script loaded the page in headless Chromium at 390 px in the dark theme and 1440 px in the light theme. It found no page overflow, equation error or clipped figure label.

Double-check:

- The advice to check the first loss against log K and to memorise one small batch is common practice. No source was opened for it.
- The table says every row trains with a gradient method. Linear regression usually does not need one, and the caption says so.
- The chapter depends on the unwritten sgd and mle stubs. It introduces the slope step and the likelihood itself, so it should read on its own.
