PASS (2026-12-30)

Checked: tensor shapes, the Q, K, V to S ratio (5.3 and 341), 2.1 GB, on-chip side lengths (313, 289, 3258, float32 221), figure coordinates, rank argument. Sources: Dao et al. sections 1, 2.2, 3.1; NVIDIA A100 whitepaper (192 KB, 164 KB shared, 40 GB).

Fixed: figure label 0.19 MB was 192 KB in binary units; the 164 KB shared-memory limit is now stated; the unsupported remark that capacity fails before time matters is replaced by 8.6 GB and 137 GB at N = 65536; recomputation speeding up the backward pass is now attributed. Rewritten to the style guide.

Added claims: 289, 8.6 GB, 137 GB (check script).

Unverified (minor): no browser render. The body is near the low end of the satellite range.

Where to look: book/chapters/attention-matrix.mdx, figure labels near the two capacity lines.

Strict review (issue #9, 2026-12-30): repaired chapter links that pointed outside the app.
