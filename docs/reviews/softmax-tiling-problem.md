DRAFTED (needs Astra verification): Tier standard.

Sources opened on 2026-12-29 with a web fetch tool, which returns summaries and short quotes: Dao et al. FlashAttention section 3.1. Milakov and Gimelshein was opened for the existing online softmax chapter and not again here.

Checks run: python3 checks/softmax-tiling-problem.py passed, npm run check passed.

Checks not run: npm run browser. It needs Chrome, which this machine lacks.

Double-check:

- The finished online softmax chapter opens with the scores 2, 1 and 4. This chapter uses 3, 1, 5 and 0 so that the examples stay distinct. Make sure the two do not repeat each other too much.
- The half extra work of a two-pass scheme counts both matrix products as equal and ignores the softmax itself.
