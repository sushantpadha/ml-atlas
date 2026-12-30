PASS (2026-12-30)

Checked: the tile and true weights, Z_1, Z_2 and the 13% share, the recombination identity, overflow thresholds for float32 and float16, two-pass FLOP factor, 1 MiB of keys and values. Sources: Dao et al. Section 3.1 and Algorithm 1; Milakov and Gimelshein Sections 3 and 3.1. Facts were checked in commit 8713bcc.

Fixed: rewritten to the style guide, with an abstract, a core statement and descriptive titles.

Added claims: the output as a sum of tile outputs weighted by Z_t/Z (follows from the identity, covered by the check script).

Unverified (minor): no browser render.

Where to look: book/chapters/softmax-tiling-problem.mdx. The next chapter, online-softmax, opens on a similar example with scores 2, 1 and 4.

Strict review (issue #9, 2026-12-30): repaired chapter links that pointed outside the app.
