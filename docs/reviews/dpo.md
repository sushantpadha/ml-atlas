DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Rafailov et al. sections 4 and 6 and the appendix results on the optimal policy and the normaliser, Razin et al. abstract and experiments.

Checks run: python3 checks/dpo.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure is a three column table.

Double-check:

- Single-chapter review requested by docs/WORK.md. Please check the sign of the gradient and that the normaliser cancels only within one prompt.
- Verified numerically: the recovered reward, the gradient, and convergence to the closed form when judges follow the comparison model exactly and every pair is compared.
- The win rates are against human reference summaries, judged by GPT-4, at the best temperature for each method. The authors did not tune the price for DPO on this task.
- The refusal numbers are for Llama-3-8B-Instruct on the training prompts of that study. The description of the pairs as two similar refusals should be checked against the PDF.
- The factor of 150 is e to the 5, rounded from 148.
