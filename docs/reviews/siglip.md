DRAFTED (needs review): Tier standard.

Sources opened: SigLIP (arXiv 2303.15343) pp. 3-4 (sections 3.2, 3.3, 4.1) and p. 9 (Table 4).

Figures:
- `siglip-fig1.webp`: Figure 1, Zhai et al., https://arxiv.org/pdf/2303.15343, CC BY 4.0. Panels cropped and rearranged into 2x2.
- `chunks.svg`: ours.

Final edit: unslop and technical-writing passes done.

Checks: `checks/siglip.py` verifies the gradient, the best constant bias and the chunked sum. `npm run check` passes. No browser pass. No multi-GPU run.

Double-check:
- Figure 1 text is small at 390 px; check it in the browser pass.
- The best-bias calculation is ours and assumes zero cosines.
