DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Hoffmann et al. abstract, section 3, tables 2 and 3 and equation 10, Besiroglu et al. parameter table and explanation, Llama 3 section 3.

Checks run: python3 checks/chinchilla.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure is a static computed curve. Its vertical range is only 0.15, so check that the axis labels make this clear.

Double-check:

- The figure uses the refit by Besiroglu et al. and not the constants printed in the Chinchilla paper. The original constants put the optimum near 70 tokens per weight.
- The refit has wide errors (A 482 plus or minus 125, B 2085 plus or minus 1293), so the exact bottom at 73 billion is soft.
- The reason given for the Kaplan result is the one the Chinchilla authors state. Other work points to further causes, such as leaving out embedding weights. The chapter does not cover those.
- The section number 3.4 for the comparison with Kaplan et al. was not confirmed in the fetched text.
- The connection to the bias-variance chapter is an analogy. Check that it helps.
