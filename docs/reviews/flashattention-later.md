DRAFTED (needs Astra verification): Tier short.

Sources opened on 2026-12-29 with a web fetch tool, which returns summaries and short quotes: Tri Dao's blog post on FlashAttention-4 (2026). The Scaling Book GPU chapter gives 1024 operations per tensor core and clock on an H100 and about 2048 on a B200.

Checks run: python3 checks/flashattention-later.py passed, npm run check passed.

Checks not run: npm run browser. It needs Chrome, which this machine lacks.

Hardware specs, as of 2026: B200 at 2250 TFLOPS for bfloat16. The per-clock rates are the authors' numbers.

Double-check:

- The H100 column is our computation. It assumes 16 exponentials per cycle on the H100, since the post says the count of those units did not change.
- Three tiles per patch reproduce the 768 cycles for shared memory. That reading is ours.
