DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Sardana et al. abstract, sections 1 and 2 and table 1, Muennighoff et al. abstract, section 6 and appendix A, Llama 3 section 3.

Checks run: python3 checks/scaling-after-chinchilla.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure is two computed lines. Check the long label under the lower line at 390 px.

Double-check:

- We derived the 1.56 trillion tokens for the 30 billion model from the optimum of their fit. The paper's text gives only the 2.84 ratio and the 28 percent, and both come out right.
- The paper gives the 28 percent under sufficient demand. We find it at 10 trillion served tokens.
- The 1900 tokens per weight for the 8 billion Llama 3 model divides the family's 15 trillion tokens by 8 billion. The paper has no separate token count for that model in the text we read.
- The last answer says that generation uses hardware less well than training. The chapter prefill-decode explains it.
- The section numbers for Muennighoff et al. need a check against the PDF.
