PASS. Checked Algorithm 1, the asymmetric Figure 5 and Table 1. Explained cropping and device statistics. The negatives come in correlated pairs, so the independent-negative information proof does not transfer directly.

Sources opened: SimCLR pp. 2-3 (section 2, Algorithm 1), p. 4 Figure 5, p. 5 Figure 6 and Table 1, p. 6 Figure 8, section 5.2. Figure 5 values read from a page render.

Figure: `mask.svg` is our own schematic after Algorithm 1.

The original SVG uses no third-party artwork or licence.

Final edit: unslop and technical-writing passes done.

Checks: `checks/simclr.py` verifies the worked batch and B=1. `npm run check` passes.

Source figures added:
- `simclr-fig2-framework.webp`: Figure 2, Chen et al., https://arxiv.org/pdf/2002.05709. Licence: arXiv non-exclusive distribution licence 1.0, not an open licence. Cropped, reproduced with credit.
- `simclr-fig4-augmentations.webp`: Figure 4, Chen et al., https://arxiv.org/pdf/2002.05709. Licence: arXiv non-exclusive distribution licence 1.0, not an open licence. Cropped, reproduced with credit. Six of ten panels, rearranged. The paper credits the original photograph to Von.grzanka, CC BY.
- `simclr-fig6-histograms.webp`: Figure 6, Chen et al., https://arxiv.org/pdf/2002.05709. Licence: arXiv non-exclusive distribution licence 1.0, not an open licence. Cropped, reproduced with credit.

Strict review (issue #9, 2026-12-30): added an abstract, a core statement and a check section, and replaced loose titles with technical ones. Added the authors' own statement on prior components (section 7), the main ImageNet result (section 6) and a question on harmful augmentations. Status moved from done to reviewed, because the sign-off covered the old text.

Figure provenance (issue #5, Part 4 batch 1, 2026-12-31): Replaced `simclr-fig2-framework.webp` with original SVG schematic diagram (`simclr-fig2-framework.svg`); old `.webp` file moved to Trash. Remainder in `simclr`: `simclr-fig4-augmentations.webp`, `simclr-fig6-histograms.webp`.

Figure provenance (issue #5, Part 4 batch 2, 2026-12-31): Replaced `simclr/simclr-fig4-augmentations.webp` and `simclr/simclr-fig6-histograms.webp` with original schematic SVGs; old `.webp` files moved to Trash.
