DRAFTED (needs Astra verification): Tier full.

Sources opened on 2026-12-29 with a web fetch tool, which returns summaries and short quotes: Dao et al. FlashAttention (Algorithms 1 and 2, Theorems 1 and 2, Figure 2 left), NVIDIA A100 whitepaper.

Checks run: python3 checks/flashattention.py passed, npm run check passed. The script compares the tiled loop with torch attention for several tile sizes, with and without a causal mask, and for large scores.

Checks not run: npm run browser. It needs Chrome, which this machine lacks.

Untested: no GPU kernel ran. The sample checks the mathematics on a CPU.

Double-check:

- Single-chapter review recommended, since this is a full tier derivation.
- The time per step splits the published L2 read bandwidth of 5120 bytes per clock evenly over the SMs. NVIDIA does not promise that each SM reaches this share.
- Algorithm 1 loops over keys outside and queries inside and stores the normalised output. We use the loop order of FlashAttention-2 and say where our accumulator differs.
- The remark that libraries leave the fast path when asked for weights holds for torch.nn.MultiheadAttention with need_weights. We did not test it on a GPU.
