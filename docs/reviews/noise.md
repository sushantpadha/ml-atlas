PASS. Checked the collection limits in CLIP section 2.2 and the uniform prior in Chuang sections 3 and 4. Both alternative losses are our derivations. Verified the finite-logit infimum, the duplicate floors and the balanced gradient for repeated marks.

Sources opened: CLIP (arXiv 2103.00020) p. 3 section 2.2. Debiased contrastive learning (arXiv 2007.00224) p. 3.

Figures: `gradients.svg` is ours, computed by `checks/noise.py`.

Final edit: unslop and technical-writing passes done.

Checks: `checks/noise.py` compares all three gradients with autograd and tests the duplicate-row floors and latent-class numbers. `npm run check` passes.

Source figures added:
- `debiased-fig1.webp`: Figure 1, Chuang et al., https://arxiv.org/pdf/2007.00224. Licence: arXiv non-exclusive distribution licence 1.0, not an open licence. Cropped, reproduced with credit.
