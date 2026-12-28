DRAFTED (needs Astra verification): Tier full.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: PyTorch Embedding reference, Press and Wolf (abstract and the definition U = V), GPT section 3.1 equation 2, GPT-2 section 2.3 and Table 2, Dosovitskiy et al. section 3.1.

Checks run: python3 checks/embeddings.py passed, npm run check passed.

Partly checked: a script opened the page in headless Chromium at 390 px (dark) and 1440 px (light) and found no page overflow, equation error or clipped figure label.

Checks not run: npm run browser, left to local testing. It needs Chrome, which this machine lacks. The figure is static and needs a look at 390 px and 1440 px in both themes.

Double-check:

- The gradient statement covers the input lookup alone. With a shared output table every row also receives a gradient from the output softmax. The text introduces sharing later and does not repeat the caveat there.
- The sentence that a large batch gradient can be small when positions disagree is reasoning, not a cited result.
- The figure draws lines between ids, table rows and outputs. Check that they stay readable on a phone.
