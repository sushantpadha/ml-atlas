DRAFTED (needs Astra verification): Tier standard.

Sources opened: Bishop sections 12.1.1 and 12.1.2, read in the PDF. Hu et al. sections 1, 4.1 and 4.2, through a web fetch tool.

Checks run on CPU: `python3 checks/pca.py` passed. `npm run check` passed.

Checks unavailable: `npm run browser`. It needs Chrome, which this machine lacks. A separate script loaded the page in headless Chromium at 390 px in the dark theme and 1440 px in the light theme. It found no page overflow, equation error or clipped figure label.

Double-check:

- Variation means the sum of squares after centring. Divide by the number of readings to get the variance.
- The Eckart and Young theorem is named from general knowledge. The script compares with 200 random subspaces and does not prove it.
- The paper writes the frozen matrix with shape d by k. Query and value matrices in GPT-3 are treated there as single matrices of width 12288 even though they are split into heads.
