DRAFTED (needs Astra verification): Tier standard.

Sources opened on 2026-12-29 with a web fetch tool, which returns summaries and short quotes: Dao et al. FlashAttention (section 3.1, appendices B.2 and B.4), FlashAttention-2 (Algorithm 2).

Checks run: python3 checks/flashattention-backward.py passed, npm run check passed. The script compares all three gradients with autograd for four tile sizes and checks the identity for D.

Checks not run: npm run browser. It needs Chrome, which this machine lacks.

Untested: no GPU kernel ran.

Double-check:

- Single-chapter review recommended for the derivation in section 2.
- Section 4 says that the published kernels own tiles of keys in the backward pass. This follows Algorithm 4 of the first paper and line 15 of Algorithm 2 in the second, which reads, updates and writes dQ.
- The statement that the backward pass reaches a lower share of the peak follows the benchmark descriptions in the FlashAttention-3 paper (740 TFLOPS is a forward number) and the count of products in the FlashAttention-4 blog.
