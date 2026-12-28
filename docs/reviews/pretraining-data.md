DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: FineWeb sections 3 and 4 and appendix E.1, Lee et al. abstract and result tables, Villalobos et al. version 2.

Checks run: python3 checks/pretraining-data.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure is a static computed curve. Look at the label beside the dot at 390 px.

Double-check:

- Token counts per stage (36, 20 and 15 trillion) are the paper's rounded figures. The removal rates of 7 and 22 percent give 14.5 trillion for the last one.
- The explanation that global removal keeps strange pages follows the authors' finding on one crawl (2013-48) and their hypothesis about small clusters. The sentence about lasting pages being crawled many times is our reading. Soften it if you disagree.
- The MMLU numbers 33 and 37 are for a 1.71 billion parameter model trained on 350 billion tokens.
- The remark that the filter's taste matches the exam is ours.
- The stock figure of 320 trillion tokens is an outside estimate with a 95 percent interval of 65 to 1700 trillion.
