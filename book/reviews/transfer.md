PASS. Checked both invariances, the per-site rotation argument, the zero case and Table 1 against the PDF. Table 2 confirms that the 7.93% result uses the sum of squares defined here, and the paper's experiments use p = 2 for the distance. The chapter now gives the reason to drop the channel index and to square before it defines the map, says that a zero student map gets no gradient under either guard, and limits the matched quantity to squared norms up to one factor.

Sources opened: Zagoruyko and Komodakis (arXiv 1612.03928) pp. 3-7, section 3.1, equations 1-2, table 1.

Figure: `channel-swap.svg` is our own, computed by `checks/transfer.py`. No third-party artwork or licence.

Final edit: unslop and technical-writing passes done.

Checks: `checks/transfer.py` verifies permutation, scale, per-site rotation invariance, the channel-scaling counterexample and the zero-gradient case.

Source figure: `fig1-attention.webp`, Figure 1, panels stacked, from https://arxiv.org/abs/1612.03928. Licence: arXiv non-exclusive distribution licence 1.0 (no reuse licence granted to third parties; embedded with attribution).

Second opinion (Astra, 2026-12-29), checked and corrected: equal grids also need matching strides and offsets.

Strict review (issue #9, 2026-12-30): added an abstract, a core statement and a check section, and replaced loose titles with technical ones. Added the other channel statistics the paper considers (section 3.1) and a question on one dominant token. Status moved from done to reviewed, because the sign-off covered the old text.

Figure permissions update (issue #5, Part 5): replaced `fig1-attention.webp` -> `fig1-attention.svg` (Original schematic adapted from Zagoruyko and Komodakis (2016), Figure 1.) No third-party artwork remains for these figures.
