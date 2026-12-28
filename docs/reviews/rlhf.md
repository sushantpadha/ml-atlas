DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: InstructGPT abstract, section 3 and compute table, Gao et al. abstract and main results, Rafailov et al. on the optimal policy.

Checks run: python3 checks/rlhf.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. One static chart and one four column table. Check the table at 390 px.

Double-check:

- The chart uses the best-of-n form d(alpha - beta d) with invented constants 1 and 0.1. The paper reports a different form, with a logarithm, for RL. The learned score as a straight line is our simplification.
- The horizontal axis is the square root of the KL in the paper. The chart says distance.
- The derivation treats the policy as a free table of probabilities. A network can only approximate the result.
- Gao et al. warn that the finding on the penalty may depend on hyperparameters. The chapter does not repeat this.
- The sentence on less varied tuned models gives one reason and has no citation.
