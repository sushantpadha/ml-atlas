DRAFTED (needs review): Tier full.

Sources opened: CLIP (arXiv 2103.00020) p. 2 Figure 1, pp. 6-8 sections 3.1.2-3.1.5, Table 1, Figures 4-5.

Figures:
- `clip-fig1-zero-shot.webp`: Figure 1 panels 2-3, https://arxiv.org/pdf/2103.00020. Licence: arXiv.org non-exclusive distribution licence 1.0, not an open licence. Cropped, reproduced with credit.
- `prompt-mean.svg`: ours, computed by `checks/zero-shot.py`.

Final edit: unslop and technical-writing passes done.

Checks: `checks/zero-shot.py` verifies the worked example, the linear head equivalence and the class addition. `npm run check` passes. No browser pass. CIFAR is left to A1.

Double-check:
- The paper says it ensembles in embedding space; the normalise, average, normalise convention is our stated choice.
- 2D example uses scale 10, not CLIP's learned scale.
