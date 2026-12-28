DRAFTED (needs review): Tier full.

Sources opened: CLIP (arXiv 2103.00020) pp. 2-8: sections 2.2-2.5, Figures 1-4. Read from the PDF.

Figures:
- `clip-fig1-training.webp`: Figure 1 panel 1, Radford et al., https://arxiv.org/pdf/2103.00020. Licence: arXiv.org non-exclusive distribution licence 1.0, not an open licence. Cropped, reproduced with credit.
- `grid.svg`: ours, computed by `checks/clip.py`.

Final edit: unslop and technical-writing passes done.

Checks: `checks/clip.py` verifies the matrix, both gradients against autograd and the cost figures. `npm run check` passes. No browser pass.

Double-check:
- ViT class token as the pooled image feature comes from the ViT design; CLIP section 2.4 does not say it.
- The 6.1 GFLOPs for RN50 is read from the x-axis of Figure 4. The "under 1%" compares it with B*d multiplications.
- d=512 is assumed for the cost example.
- Figure 3 pseudocode labels its two losses by axis; the average is symmetric, so the chapter does not discuss it.
