DRAFTED (needs Astra verification): Tier full.

Sources opened: Bishop sections 6.1 and 6.2, read in the PDF. Rahimi and Recht, through a web fetch tool.

Checks run on CPU: `python3 checks/kernels.py` passed. `npm run check` passed.

Checks unavailable: `npm run browser`. It needs Chrome, which this machine lacks. A separate script loaded the page in headless Chromium at 390 px in the dark theme and 1440 px in the light theme. It found no page overflow, equation error or clipped figure label.

Double-check:

- The chapter says a kernel method may need every training example at prediction time. Support vector machines keep only the touching ones.
- The rate 1/sqrt(D) for random features follows from averaging D independent terms and is checked numerically. The paper states exponential bounds.
- The claim that exp(q.k) with shared features is a valid kernel follows from sums and products of valid kernels. The script checks one example.
