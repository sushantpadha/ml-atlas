DRAFTED (needs Astra verification): Tier full.

Sources opened: Zhang et al. sections 1 to 3 and tables 1 and 2, Recht et al. sections 1, 3 and 5, both through a web fetch tool. Dive into Deep Learning section 3.6, read as markdown from the book's repository.

Checks run on CPU: `python3 checks/generalisation.py` passed. `npm run check` passed.

Checks unavailable: `npm run browser`. It needs Chrome, which this machine lacks. A separate script loaded the page in headless Chromium at 390 px in the dark theme and 1440 px in the light theme. It found no page overflow, equation error or clipped figure label.

Double-check:

- The networks in table 1 with random labels reached between 99.34 and 100 percent. The chapter quotes 100 for the kind that also reached 89.05 with true labels.
- Recht et al. call the shift in distribution their leading hypothesis and cannot rule out milder adaptivity. The chapter says they suspect.
- The sentence that a small change cost more than a decade of reuse compresses their conclusion. Check the tone.
- The remark about one-pass training holds only without duplicates and says so. No source was opened for it.
