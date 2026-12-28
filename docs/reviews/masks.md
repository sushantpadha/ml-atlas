DRAFTED (needs Astra verification): Tier full.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Vaswani et al. section 3.2.3, PyTorch 2.16 scaled_dot_product_attention reference, PyTorch 2.9 MultiheadAttention reference.

Checks run: python3 checks/masks.py passed, npm run check passed.

Partly checked: a script opened the page in headless Chromium at 390 px (dark) and 1440 px (light) and found no page overflow, equation error or clipped figure label.

Checks not run: npm run browser, left to local testing. It needs Chrome, which this machine lacks. The figure is static and needs a look at 390 px and 1440 px in both themes.

Double-check:

- The MultiheadAttention source is the 2.9 page while the other PyTorch sources are 2.16. The script confirms the behaviour on torch 2.16.
- Empty rows. A plain softmax gives NaN, but scaled_dot_product_attention in torch 2.16 returned zeros on CPU. Other versions and GPU kernels were not tested.
- "Copy a mask from one to the other and the model reads only the future" holds for a strict reading of the causal triangle. The diagonal is also hidden in that case, and the last row becomes empty.
