DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Wei et al. definition, table 1 and discussion of metrics, Schaeffer et al. abstract, toy model and results.

Checks run: python3 checks/emergence.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure shows two computed curves with invented constants, and the caption says so. Check the 1e26 label at the right edge.

Double-check:

- The figure is an invented model. The constants 0.7 and 0.3 were chosen so that the jump falls near 1e23.
- Wei et al. place three-digit arithmetic at 13 billion weights and 2.3e22 training FLOPs for GPT-3.
- The 92 percent refers to BIG-Bench abilities under Multiple Choice Grade or Exact String Match.
- Wei et al. describe jumps on classification tasks. We wrote multiple choice tasks. Check the wording against the paper.
- The section numbers in the last paragraph need a check against the PDFs.
