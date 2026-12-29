PASS. Verified the loss and block exchange in Zhai sections 3.2 and 3.3, Figure 2 and Table 4. Derived the prior log odds for independent pairs and separated score storage from embedding storage. The simulated exchange uses one CPU.

Sources opened: SigLIP (arXiv 2303.15343) pp. 3-4 (sections 3.2, 3.3, 4.1) and p. 9 (Table 4).

Figures:
- `siglip-fig1.webp`: Figure 1, Zhai et al., https://arxiv.org/pdf/2303.15343, CC BY 4.0. Extracted panel (c) from PDF page 3 for phone legibility.
- `chunks.svg`: ours.

Final edit: unslop and technical-writing passes done.

Checks: `checks/siglip.py` verifies the gradient, the best constant bias and the chunked sum. `npm run check` passes. No multi-GPU run.

Source figures added:
- `siglip-fig2-batch.webp`: Figure 2 left panel, Zhai et al., https://arxiv.org/pdf/2303.15343. Licence: CC BY 4.0. Cropped.
