PASS. Checked the collection limits in CLIP section 2.2 and the uniform prior in Chuang sections 3 and 4. Both alternative losses are our derivations. Verified the finite-logit infimum, the duplicate floors and the balanced gradient for repeated marks.

Sources opened: CLIP (arXiv 2103.00020) p. 3 section 2.2. Debiased contrastive learning (arXiv 2007.00224) p. 3.

Figures: `gradients.svg` is ours, computed by `checks/noise.py`.

Final edit: unslop and technical-writing passes done.

Checks: `checks/noise.py` compares all three gradients with autograd and tests the duplicate-row floors and latent-class numbers. `npm run check` passes.

Source figures added:
- `debiased-fig1.webp`: Figure 1, Chuang et al., https://arxiv.org/pdf/2007.00224. Licence: arXiv non-exclusive distribution licence 1.0, not an open licence. Cropped, reproduced with credit.

Strict review (issue #9, 2026-12-30): added an abstract, a core statement and a check section, and replaced loose titles with technical ones. Class probability was written in two ways. It is now eta throughout, as in the appendix. Status moved from done to reviewed, because the sign-off covered the old text.

Figure provenance (issue #5, Part 4 batch 2, 2026-12-31): Replaced `noise/debiased-fig1.webp` with original schematic SVG (`noise/debiased-fig1.svg`); old `.webp` moved to Trash.
