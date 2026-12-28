DRAFTED (needs Astra verification): Tier standard.

Sources opened: Tibshirani sections 2.1, 2.3 and 5, through a web fetch tool that lost the equations. Bishop section 3.1.4, read in the PDF. Scaling Monosemanticity was opened for the interpretability chapter.

Checks run on CPU: `python3 checks/lasso.py` passed. `npm run check` passed.

Checks unavailable: `npm run browser`. It needs Chrome, which this machine lacks. A separate script loaded the page in headless Chromium at 390 px in the dark theme and 1440 px in the light theme. It found no page overflow, equation error or clipped figure label.

Double-check:

- The fetched copy of Tibshirani did not show the soft threshold formula. The chapter derives it and the script checks it.
- The published sparse autoencoder weighs each coefficient by the length of its dictionary entry. The chapter only says that it charges for the sizes of the coefficients.
- The step size bound is the usual one for proximal gradient descent. No source was opened for it.
- The forty measurements in the opening are invented to set the scene and have no data behind them.
