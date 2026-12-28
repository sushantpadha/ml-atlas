DRAFTED (needs Astra verification): Tier standard.

Sources opened on 2026-12-29 with a web fetch tool, which returns summaries and short quotes: Shah et al. FlashAttention-3 (section 3, Tables 2 and 3, benchmarks), NVIDIA H100 page, FlashAttention-2 abstract.

Checks run: python3 checks/flashattention-3.py passed, npm run check passed. The script simulates the schedules and an 8-bit rounding with one scale per tensor.

Checks not run: npm run browser. It needs Chrome, which this machine lacks.

Untested: no GPU kernel ran. No FP8 hardware arithmetic was used. The script rounds to integers with a scale, while the paper uses FP8 formats.

Hardware specs: H100 SXM at half of the published 1979 TFLOPS, because that figure assumes sparsity.

Double-check:

- Section 1 says that a warp on the A100 has to wait for its tensor core result in practice. The paper contrasts synchronous and asynchronous instructions. Please check the wording.
- The ablation names three settings. We describe 582 as running without overlap inside a team and 570 as running without specialised warps, following Table 2.
- The remark on the RTX 4050 is an inference from its generation.
