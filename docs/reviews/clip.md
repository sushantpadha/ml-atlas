PASS. Verified CLIP Figures 1 to 4 and sections 2.3 to 2.5 and ViT section 3.1 for class pooling. Rechecked 6.1 GFLOPs against twice Bd at assumed width 512. Tested that a row offset changes column rankings. A globally unique offset needs connected support, so the example uses the direct invariance instead.

Sources opened: CLIP (arXiv 2103.00020) pp. 2-8: sections 2.2-2.5, Figures 1-4. Read from the PDF.

Figures:
- `clip-fig1-training.webp`: Figure 1 panel 1, Radford et al., https://arxiv.org/pdf/2103.00020. Licence: arXiv.org non-exclusive distribution licence 1.0, not an open licence. Cropped, reproduced with credit.
- `grid.svg`: ours, computed by `checks/clip.py`.

Final edit: unslop and technical-writing passes done.

Checks: `checks/clip.py` verifies the matrix, both gradients against autograd and the cost figures. `npm run check` passes.
