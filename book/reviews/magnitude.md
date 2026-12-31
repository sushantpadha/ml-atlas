PASS. Recomputed the Taylor example, the rescaling, the refit and all quoted values of Han et al. sections 3 to 4.2 and Table 1. The reported results are no longer credited to a global count, since the paper uses a threshold per layer. The effect of weight decay on the scale split is now derived for the example. Added a loss with equal curvatures whose smaller weight costs more to delete, the storage count of a sparse layer, and a corrected description of Figure 7, where some survivors return toward zero. The Taylor argument, the rescaling example and the refit are ours.

Sources opened:

- han (arXiv 1506.02626), pp. 1-5: sections 3, 3.3, 3.4, 4.1, 4.2 and Table 1, from the PDF.

Figure: `paths.svg` is our own, computed by `checks/magnitude.py`. No third-party artwork or licence. Han Figure 2 is cited, not reproduced.

Checks: `checks/magnitude.py`, `npm run check` and `npm run browser` passed on the merged chapters.

Source figures:

- `synapses.webp`: Han et al., Figure 3, https://arxiv.org/abs/1506.02626. arXiv non-exclusive distribution licence (http://arxiv.org/licenses/nonexclusive-distrib/1.0/).
- `weights.webp`: Han et al., Figure 7, https://arxiv.org/abs/1506.02626. arXiv non-exclusive distribution licence (http://arxiv.org/licenses/nonexclusive-distrib/1.0/).

Second opinion (Astra, 2026-12-29), checked and corrected: biases of units without inputs, and L2 against decoupled decay.

Strict review (issue #9, 2026-12-30): added an abstract, a core statement and a check section, and replaced loose titles with technical ones. Added the history from 1989 and a question on normalisation gains. Status moved from done to reviewed, because the sign-off covered the old text.

Figure permissions update (issue #5, Part 5): replaced `synapses.webp` -> `synapses.svg` (Original schematic adapted from Han et al., Figure 3.) No third-party artwork remains for these figures.

- Replaced `figures/magnitude/weights.webp` with original qualitative SVG `figures/magnitude/weights.svg` (Han et al. 2015 Fig. 7; no raw counts fabricated).
