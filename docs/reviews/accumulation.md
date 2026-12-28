DRAFTED (needs Astra verification): Tier full.

Sources opened on 2026-12-29: OpenCLIP README 2.32 (web fetch, short quotes). The PyTorch 2.16 AMP examples page, on gradient accumulation and clipping (web fetch, short quotes).

Checks run: python3 checks/accumulation.py passed, npm run check passed.

Checks not run: npm run browser. It needs Chrome, which this machine lacks.

Double-check:

- needs lists sgd and gradients, which cover the update. Learning rate advice is kept to one sentence without a rule.
- The statement on small microbatches being slower follows from the tensor core chapter and was not measured.
