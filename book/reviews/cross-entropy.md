PASS. Every remaining claim is supported or listed below as minor and unverified.

## Checked

- Rederived the decomposition, Brier identity, both directions of the locality proof, the code-length bounds, the likelihood identity, moment matching, the MAP formula and the two Beta modes.
- Read the cited pages of Shannon, Gneiting and Raftery, Dawid et al., Parry et al., Deletang et al., Hui and Belkin, Bishop, Murphy, Duchi and Shalev-Shwartz and Ben-David, including every number in the two experiment tables and paragraphs.
- `checks/cross-entropy.py` passes.

## Fixed

- The zero-one loss as stated gave a uniform forecast zero loss, so it was not proper. Tied modes now share the reward.
- Hardy-Weinberg: the counts' middle frequency is attainable alone. What no theta does is match all three.
- Narrowed three citations: Shalev-Shwartz and Ben-David lemma 7.6 covers prefix codes only and p. 345 the unconditional objective only, and Murphy's forms on pp. 139-140 are empirical.
- Hyvarinen (2005) now gets credit for the derivative rule before Parry et al. (2012).
- Removed as unsupported: that some authors call the divergence cross-entropy, and that the spherical score is rarely used.
- Tightened: uniform convergence as the usual argument, sigma(x) known, the forward divergence estimable only up to a constant, plug-in entropy at most H(p) on average, conditional entropy never rising, finite H(p) in the abstract.
- Page anchors for Hui and Belkin and for the Gneiting figure.
- Voice: removed two repetitions. The chapter otherwise already met the guide.

## Added claims

- KL breaks the triangle inequality on a two-outcome example (check script).
- Zero-one tie rule (Gneiting and Raftery, example 4, and check script).

## Unverified

- Bernardo (1979), Good (1952), Brier (1950), Kullback and Leibler (1951), McCarthy (1956), Savage (1971), Selten (1998) and Hyvarinen (2005) were not opened. They are cited through the surveys and papers named.
- No published proof of the locality theorem without regularity assumptions is recorded in the source pack. The appendix gives our own.
- Deletang's abstract gives 43.4% and 16.4% for ImageNet and LibriSpeech, Table 1 gives 48.0% and 21.0%. The chapter uses Table 1 and says they differ.
- The Bishop link returns 403 to `curl`, as does the address in `book/sources.json`. The text was checked in the local copy.

## Where to look

- `alternatives` (zero-one loss) and `decomposition` (triangle example).
- Figure licences: only the two Deletang figures are clearly reusable (CC BY 4.0). The Gneiting, Shannon and Hui and Belkin figures have no stated reuse licence, and cropping Murphy's CC-BY-NC-ND figure may count as a derivative. Keep them to private review until cleared.

Strict review for issue #9 (2026-12-30): read in full. Murphy figure 6.3 (CC BY-NC-ND, cropped) is replaced by our own computed figure, with its numbers asserted in `checks/cross-entropy.py`. Bishop figure 10.3 confirmed as the model for the arrangement. Deletang et al. is CC BY 4.0.

Figure audit (#5, 2026-12-31): 5 referenced `.webp` figure(s) unresolved (licence unchecked; replace or verify permission). See `docs/figure-audit.md`.

Figure audit update (#5, Batch 1): replaced `cross-entropy/shannon-binary-entropy.webp` with original computed `shannon-binary-entropy.svg` (`checks/figures_part0.py`).

Figure audit update (#5, Batch 3): replaced `cross-entropy/gneiting-brier-log.webp` and `cross-entropy/deletang-arithmetic-coding.webp` with original computed/schematic `gneiting-brier-log.svg` and `deletang-arithmetic-coding.svg` (`checks/figures_part0_batch3.py`).

Figure audit update (#5, Batch 4): verified exact primary arXiv license for `cross-entropy/deletang-model-size.webp` (`https://arxiv.org/abs/2309.10668`, CC BY 4.0) and added license to caption; replaced `cross-entropy/hui-belkin-librispeech.webp` with labeled qualitative schematic `hui-belkin-librispeech.svg` (no extracted empirical points). Superseded `.webp` file removed.
