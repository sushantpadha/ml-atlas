PASS. Verified the loss, block exchange and Figure 2 in Zhai sections 3.2 to 4.1, and all five rows of Table 4. Derived the population logit, the best constant bias and the score counts for full, local and chunked storage. Added the run without a bias, which shows that the bias helped only with a negative start. The simulated exchange uses one CPU.

Sources opened: SigLIP (arXiv 2303.15343) pp. 3-4 (sections 3.2, 3.3, 4.1) and p. 9 (Table 4).

Figures:
- `siglip-fig1.webp`: Figure 1, Zhai et al., https://arxiv.org/pdf/2303.15343, CC BY 4.0. Extracted panel (c) from PDF page 3 for phone legibility.
- `chunks.svg`: ours.

Final edit: unslop and technical-writing passes done.

Checks: `checks/siglip.py` verifies the gradient, the best constant bias and the chunked sum. `npm run check` passes. No multi-GPU run.

Source figures added:
- `siglip-fig2-batch.webp`: Figure 2 left panel, Zhai et al., https://arxiv.org/pdf/2303.15343. Licence: CC BY 4.0. Cropped.

Strict review (issue #9, 2026-12-30): added an abstract, a core statement and a check section, and replaced loose titles with technical ones.  Status moved from done to reviewed, because the sign-off covered the old text.

Figure provenance (issue #5, Part 4 batch 2, 2026-12-31): Verified CC BY 4.0 licence on arXiv:2303.15343 for `siglip-fig1.webp` and `siglip-fig2-batch.webp`.
