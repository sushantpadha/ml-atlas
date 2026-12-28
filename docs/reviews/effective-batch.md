DRAFTED (needs Astra verification): Tier full.

Sources opened on 2026-12-29 with a web fetch tool, which returns summaries and short quotes: Gao et al. (abstract, method, equations 5 and 6), OpenCLIP README 2.32 (Gradient accumulation).

Checks run: python3 checks/effective-batch.py passed, npm run check passed. The script checks that cached gradients equal full-batch gradients for four slice sizes and that plain accumulation differs.

Checks not run: npm run browser. It needs Chrome, which this machine lacks.

Double-check:

- OpenCLIP recomputes one microbatch at a time inside the full loss with the other embeddings held constant, and it computes the loss once per microbatch. We call it equivalent because each full loss gives one microbatch its complete embedding gradient. We read the README and not the training code.
- The 20 percent overhead is their measurement. A third is our count.
- The sample does not touch the TinyCLIP code. It is a general technique, not a starter task solution.
