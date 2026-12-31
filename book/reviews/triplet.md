PASS. Checked the FaceNet constraint, margin and mining rule. Compared the hinge against its value at collapse with a fixed set of triplets, including the zero gradients there. The earlier metric-learning chapter covers neighbours. Here the emphasis is sampling.

Sources opened: FaceNet (arXiv 1503.03832) pp. 3-4, sections 3.1-3.2 and equations 1-4, read from the PDF.

Figure: `hinge.svg` is our own, computed by `checks/triplet.py`.

The original SVG uses no third-party artwork or licence.

Final edit: unslop and technical-writing passes done. Corrected the triplet count to quadratic for a bounded number of photos per identity.

Checks: `checks/triplet.py` and `npm run check` pass.

Source figures added:
- `facenet-fig3.webp`: Figure 3, Schroff et al., https://arxiv.org/pdf/1503.03832. Licence: arXiv non-exclusive distribution licence 1.0, not an open licence. Cropped, reproduced with credit.

Strict review (issue #9, 2026-12-30): added an abstract, a core statement and a check section, and replaced loose titles with technical ones. Added the large-margin nearest-neighbour origin and the LFW result with its training-set size (FaceNet sections 1, 5 and 5.6). The page had no measured result. Status moved from done to reviewed, because the sign-off covered the old text.

Figure provenance (issue #5, Part 4 batch 1, 2026-12-31): Replaced `facenet-fig3.webp` with original SVG schematic diagram (`facenet-fig3.svg`); old `.webp` file moved to Trash.
