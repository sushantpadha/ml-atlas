PASS. Verified CLIP Figures 1 to 4 and sections 2.3 to 2.5 and ViT section 3.1 for class pooling. Rechecked 6.1 GFLOPs against twice Bd at assumed width 512. Tested that a row offset changes column rankings. A globally unique offset needs connected support, so the example uses the direct invariance instead.

Sources opened: CLIP (arXiv 2103.00020) pp. 2-8: sections 2.2-2.5, Figures 1-4. Read from the PDF.

Figures:
- `clip-fig1-training.svg`: original schematic replacing `clip-fig1-training.webp` (Figure 1 panel 1, Radford et al., https://arxiv.org/pdf/2103.00020, arXiv.org non-exclusive distribution licence 1.0 — not an open licence). No third-party artwork remains.
- `grid.svg`: ours, computed by `checks/clip.py`.

Final edit: unslop and technical-writing passes done.

Checks: `checks/clip.py` verifies the matrix, both gradients against autograd and the cost figures. `npm run check` passes.

## Survey draft

The survey derives the shared PMI optimum under full support and independent marginal negatives. The width result follows by adding a rank-one constant matrix. The noisy-caption example attains the bound with unit vectors from a regular simplex. The CPU script checks the PMI rank, the score matrix rank and the simplex construction.

The source pack records which historical accounts were read through Radford et al. The new survey awaits the owner's reading and deep technical review.

Strict review (issue #9, 2026-12-30): no change. The theorem, its conditions and the pointers to moved evidence read well.

Figure provenance (issue #5, Part 4 batch 2, 2026-12-31): Replaced `clip/clip-fig2-efficiency.webp` with original schematic SVG (`clip/clip-fig2-efficiency.svg`); old `.webp` moved to Trash.
