DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Wang et al. method, results and ablations, Brown et al. on coverage and majority voting.

Checks run: python3 checks/self-consistency.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure has two computed curves on a log axis. Check the labels at 390 px.

Double-check:

- The two questions are invented. Their distributions are in the script.
- The sample count of 1 over the squared gap is an order of magnitude.
- The MATH figures in Brown et al. come from Llama-3-8B-Instruct on a subset of problems.
- The explanation for why weighting does not help follows the authors' remark that the model gives similar probabilities to its solutions. Confirm in section 2.
- The figure treats samples as independent, which holds for samples with separate random seeds given the question.
