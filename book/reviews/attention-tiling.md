PASS (2026-12-30)

Checked: traffic formula, b > d_h/2 and factor 4, 96 KB and 256 KB, 1 MiB of keys and values, L2 to HBM bandwidth ratio. Sources: Dao et al. Algorithm 1, Theorem 2, Proposition 3; FlashAttention-2 (loop order, Triton credit); A100 whitepaper (L2 40 MB, 5120 bytes per clock, 1555 GB/s).

Fixed: the claim that square tiles of side proportional to M/d_h give N^2 d_h^2 / M was wrong, since the patch outgrows M once M is much larger than d_h^2; replaced by rectangular tiles, with a check. The L2 saving is now conditional on residency. Proposition 3 is limited to what it states. Rewritten to the style guide.

Added claims: b_q = M/(8 d_h), b_k = min(b_q, d_h) (our constants, check script); Tillet's loop order (FlashAttention-2).

Unverified (minor): L2 residency is assumed, not measured; no browser render.

Where to look: book/chapters/attention-tiling.mdx, "How the traffic scales with fast memory".

Strict review (issue #9, 2026-12-30): repaired chapter links that pointed outside the app.
