DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: S4 paper sections 2.1 to 2.4, Mamba abstract, section 3 and Theorem 1.

Checks run: python3 checks/state-space-models.py passed, npm run check passed.

Partly checked: a script opened the page in headless Chromium at 390 px (dark) and 1440 px (light) and found no page overflow, equation error or clipped figure label.

Checks not run: npm run browser, left to local testing. It needs Chrome, which this machine lacks. The figure is a table with four columns. Check it at 390 px.

Double-check:

- S4 uses a bilinear discretisation. The chapter gives the zero-order hold form, which Mamba uses.
- The chapter leaves out the HiPPO matrix by name. The fetched S4 text was ambiguous about the sign of its diagonal, so check the paper before adding it in a later pass.
- The state size symbol is s here because N means tokens in this atlas. The papers use N for the state size.
- The claim that S4 "showed how to choose and compute A" compresses the paper. Its own headline is the efficient computation, and the choice of matrix builds on earlier work.
- The accent in the third author's name is dropped to keep the ledger ASCII.
