DRAFTED (needs Astra verification): Tier standard.

Sources opened: Bishop sections 9.2.2, 9.3.2 and 9.4, read in the PDF. Singh et al. introduction and section 3, through a web fetch tool.

Checks run on CPU: `python3 checks/em.py` passed. `npm run check` passed.

Checks unavailable: `npm run browser`. It needs Chrome, which this machine lacks. A separate script loaded the page in headless Chromium at 390 px in the dark theme and 1440 px in the light theme. It found no page overflow, equation error or clipped figure label.

Double-check:

- The spreads and the equal proportions are fixed at known values to keep the example small. Full EM would also refit those.
- The board under a ceiling is an analogy for a lower bound that touches the function at the current parameters.
- The sentence on mixture of experts compares two softmax mixtures. It does not claim that modern routers are trained with EM.
