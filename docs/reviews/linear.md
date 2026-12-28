DRAFTED (needs Astra verification): Tier full.

Sources opened: Bishop sections 3.1.1 to 3.1.3, read in the PDF. CS229 notes sections 1.1 to 1.3, through a web fetch tool. Dive into Deep Learning section 3.1, read as markdown from the book's repository.

Checks run on CPU: `python3 checks/linear.py` passed. `npm run check` passed.

Checks unavailable: `npm run browser`. It needs Chrome, which this machine lacks. A separate script loaded the page in headless Chromium at 390 px in the dark theme and 1440 px in the light theme. It found no page overflow, equation error or clipped figure label.

Double-check:

- The operation counts Bd^2, d^3/3 and 2Bd are leading terms for a dense problem and a Cholesky solve. No source was opened for them.
- The remark that forming X^T X squares the condition number is standard numerical advice. Bishop only says that direct solution can be numerically difficult.
- The claim about random features says training error almost always drops. The script checks one draw.
