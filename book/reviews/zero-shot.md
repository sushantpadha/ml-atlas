PASS. Checked CLIP sections 3.1.2 to 3.1.5 and Figures 1, 4 and 5. Distinguished caption format from sense disambiguation. The unit mean convention and scale ten are illustrative. Verified both identities for the prompt mean.

Sources opened: CLIP (arXiv 2103.00020) p. 2 Figure 1, pp. 6-8 sections 3.1.2-3.1.5, Table 1, Figures 4-5.

Figures:
- `clip-fig1-zero-shot.webp`: Figure 1 panels 2-3, https://arxiv.org/pdf/2103.00020. Licence: arXiv.org non-exclusive distribution licence 1.0, not an open licence. Cropped, reproduced with credit.
- `prompt-mean.svg`: ours, computed by `checks/zero-shot.py`.

Final edit: unslop and technical-writing passes done.

Checks: `checks/zero-shot.py` verifies the worked example, the linear head equivalence and the class addition. `npm run check` passes. CIFAR is left to A1.

Strict review (issue #9, 2026-12-30): added an abstract, a core statement and a check section, and replaced loose titles with technical ones.  Status moved from done to reviewed, because the sign-off covered the old text.

Figure provenance (issue #5, Part 4 batch 2, 2026-12-31): Replaced `zero-shot/clip-fig1-zero-shot.webp`, `clip/clip-fig13-shift.webp`, and `clip/fang-fig1-robustness.webp` with original schematic SVGs; old `.webp` files moved to Trash. Retained verified CC BY 4.0 figures `clip/udandarao-fig2-frequency.webp` (arXiv:2404.04125) and `clip/cherti-fig1-compute.webp` (arXiv:2212.07143).
