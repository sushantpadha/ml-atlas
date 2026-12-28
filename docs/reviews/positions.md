DRAFTED (needs Astra verification): Tier full.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Vaswani et al. section 3.5, GPT section 4.1, Dosovitskiy et al. section 3.1. GPT-2 section 2.3 gives the 1024 token context.

Checks run: python3 checks/positions.py passed, npm run check passed.

Partly checked: a script opened the page in headless Chromium at 390 px (dark) and 1440 px (light) and found no page overflow, equation error or clipped figure label.

Checks not run: npm run browser, left to local testing. It needs Chrome, which this machine lacks. The figure is static and needs a look at 390 px and 1440 px in both themes.

Double-check:

- The causal mask remark. The script shows that the two toy sentences differ under a causal mask without positions. No paper is cited for how well a trained causal model exploits this.
- The statement that the slowest hand takes tens of thousands of tokens per turn. For width 512 the slowest period is about 60611 tokens. The text keeps it qualitative.
- The figure paths are asserted against the formula in the script. Check the overlap of the two curves by eye.
