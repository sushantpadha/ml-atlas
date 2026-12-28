DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Mistral 7B section 2 and Table 1, Longformer section 3.1.

Checks run: python3 checks/sliding-window.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure is static and needs a look at 390 px and 1440 px in both themes.

Double-check:

- Mistral states a reach of W times k. We count exactly 1 + L(W - 1) with the token itself inside the window. Confirm that their window includes the current token.
- Mistral Table 1 lists a context length of 8192 beside the 4096 window. The chapter does not mention that the reach far exceeds it.
- The figure has 36 cells. Check it on a phone.
