DRAFTED (needs Astra verification): Tier full.

Sources opened on 2026-12-29: Micikevicius et al. sections 3.1 to 3.3 (web fetch, short quotes), the torch.autocast and GradScaler docstrings in the installed PyTorch 2.16, NVIDIA A100 whitepaper and T4 datasheet (web fetch).

Checks run: python3 checks/precision.py passed, npm run check passed.

Checks not run: npm run browser. It needs Chrome, which this machine lacks.

Untested GPU code: the sample ran on a CPU with bfloat16. The chapter says so.

Double-check:

- The URL of the AMP page follows the pattern of the other PyTorch 2.16 links in the ledger. We read the same docstrings from the installed package and did not open the page itself.
- The table counts a short copy of all weights at once. Autocast casts per operation and caches the copies inside the region, so 0.2 GB is an upper estimate.
- The T4 supports bfloat16 in PyTorch only by emulation, if at all. We state that the tensor cores gained bfloat16 with the A100.
- The memory table uses invented round counts.
