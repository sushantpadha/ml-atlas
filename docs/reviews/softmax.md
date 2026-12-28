DRAFTED (needs Astra verification): Tier full.

Sources opened: Bishop section 4.3.4, read in the PDF. Dive into Deep Learning section 4.1, read as markdown from the book's repository. CLIP section 2.3 was opened for the tour chapter and is cited there.

Checks run on CPU: `python3 checks/softmax.py` passed. `npm run check` passed.

Checks unavailable: `npm run browser`. It needs Chrome, which this machine lacks. A separate script loaded the page in headless Chromium at 390 px in the dark theme and 1440 px in the light theme. It found no page overflow, equation error or clipped figure label.

Double-check:

- The figure writes scores as before -> after with arrow characters inside the SVG. The prose stays ASCII.
- The cloud photo with a share of 0.95 is an illustration and not a measurement.
- The remark about applying a softmax twice describes PyTorch's documented input (raw scores). The words slowly and badly are a judgement.
- The chapter leaves the temperature divisor of CLIP to the temperature chapter and says so only through a link.
