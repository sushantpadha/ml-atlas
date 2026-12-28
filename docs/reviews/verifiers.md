DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Cobbe et al. dataset, method and results on the number of completions, Brown et al. on coverage.

Checks run: python3 checks/verifiers.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure has two computed curves and a label close to the top edge. Check it at 390 px.

Double-check:

- The trap model is ours. In it a trap outranks every right answer, and the judge otherwise picks a right answer whenever one exists. The best number of samples there is 44.
- The paper's 400 is for its 6 billion verifier on GSM8K.
- The statement that the model shares blind spots with itself as a judge has no citation.
- The section numbers for Cobbe et al. need a check against the PDF.
