DRAFTED (needs Astra verification): Tier standard.

Sources opened: Bishop section 9.1, read in the PDF. Arthur and Vassilvitskii and van den Oord et al., through a web fetch tool.

Checks run on CPU: `python3 checks/k-means.py` passed. `npm run check` passed.

Checks unavailable: `npm run browser`. It needs Chrome, which this machine lacks. A separate script loaded the page in headless Chromium at 390 px in the dark theme and 1440 px in the light theme. It found no page overflow, equation error or clipped figure label.

Double-check:

- The cost of 122.8 in the figure is measured after the buoys move and before the boats choose again. With new choices it is 62.3.
- The k-means++ bound compares with the best clustering for the same number of centres.
- The remark that vector search shrinks its tables with codebooks refers to product quantisation. No source was opened for it.
