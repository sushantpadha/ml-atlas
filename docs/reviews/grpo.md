DRAFTED (needs Astra verification): Tier full.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: DeepSeekMath equations 3 and 4 and section 4.2, DeepSeek-R1 on GRPO settings, Liu et al. on both biases, Ahmadian et al. on leave-one-out.

Checks run: python3 checks/grpo.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure is a three column table with two empty cells.

Double-check:

- Single-chapter review requested by docs/WORK.md. Please check the leave-one-out identity and the claim that the bias is a pure factor of (G - 1) / G. It holds without the division by the spread.
- Verified numerically: the gradient of the printed loss against advantage over length, the exact expectation over all groups, and the KL identity.
- The standard deviation uses the population form, which divides by G. The paper does not say which form it uses. With the sample form the first advantage would be 1.5.
- At the first pass the ratio is one and the drift gradient is zero because the reference equals the policy in the example.
- The claim that Dr. GRPO kept accuracy rests on the authors' runs with small models.
- DeepSeekMath raised MATH from 46.8 to 51.7 percent starting from its instruction-tuned 7 billion model.
- The sentence that most open reasoning projects have tried GRPO has no citation.
