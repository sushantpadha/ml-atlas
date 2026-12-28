DRAFTED (needs Astra verification): Tier standard.

Sources opened on 2026-12-29: NVIDIA A100 whitepaper pages 15, 20, 24 and Table 4 (web fetch, short quotes), H100 page (web fetch), the Scaling Book GPU and roofline chapters (read from its repository, dated 2026-12-13).

Checks run: python3 checks/tensor-cores.py passed, npm run check passed.

Checks not run: npm run browser. It needs Chrome, which this machine lacks.

Double-check:

- The whitepaper says 256 multiply-adds per clock and an 8 by 4 by 8 product. The count of 128 register operands includes 64 accumulators and is our own estimate. NVIDIA does not publish the register traffic.
- The table in the whitepaper prints 42 tensor cores per SM. Its text and its totals say 4, which the chapter uses.
- The Scaling Book calls its 1024 for the H100 a guess from published peaks.
- The slowdown model assumes that both kinds of work run at their peak and never overlap.
- The statement that float32 matrix products may run on the ordinary cores depends on the card and on the setting of torch.set_float32_matmul_precision.
