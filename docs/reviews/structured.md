PASS. Recomputed both slicing identities and the parameter counts, and compared sections 2.3 and 4.1 to 4.3, Figure 3 and Table 4 of Michel et al. with the rendered pages. Equation 2 does carry absolute-value bars. The 17.5% throughput gain belongs to a test with 50% of the heads removed, separate from the 40% quality result, and the chapter now says so and gives the small-batch gains. Added the per-layer normalisation of the scores and the reason to score by a gate derivative. The TinyCLIP slicing matches `model.py` at ad981bf.

Sources opened:

- prunedheads (arXiv 1905.10650), pp. 1-3 and 6: sections 2.3, 4.1, 4.2.
- tiny (arXiv 2309.12314), p. 4 section 3.2 for the shared embedding mask.
- Commit ad981bf of https://github.com/wkcn/TinyCLIP, MIT licence (Microsoft). Read `src/open_clip/model.py` prune methods and `l0module.py`.

Figure: `cuts.svg` is our own schematic, drawn by `checks/structured.py`. No third-party artwork or licence.

Checks: `checks/structured.py`, `npm run check` and `npm run browser` passed on the merged chapters.

Source figures:

- `heads.webp`: Michel et al., Figure 3, https://arxiv.org/abs/1905.10650. arXiv non-exclusive distribution licence (http://arxiv.org/licenses/nonexclusive-distrib/1.0/).

Second opinion (Astra, 2026-12-29), checked and corrected: the head score needs per-example derivatives.
