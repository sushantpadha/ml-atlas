PASS. Checked TinyCLIP sections 3.2, 4.1 and 4.3, Tables 3 and 4, Figures 4 and 5, supplement Table 11 and the slicing and pruning code. Corrected the teacher's training data to LAION-2B and the contents of a front QKV slice. The evidence for cutting text depth and image width now precedes the rule, with the supplement's direct test of both cuts. Tables 3, 4 and 11 are ablations of at most one epoch in the rows quoted. The paper's main text gives an image width of 526 and supplement Table 9 gives an average of 537 for a 50% model. The chapter uses the main text.

Sources opened: TinyCLIP pp. 3-4 (section 3.2, Fig. 3, Eqs. 4-5) and pp. 7-8 (Tables 3-4, Figs. 4-5). Supplement pp. 2-3, Tables 9 and 11. Repo `weight_inherit.py` 50-135, `model.py` 137-206 and 645-660, `l0module.py`.

Figures: `slices.svg`, ours, schematic, from `checks/inheritance.py`. Repo code is MIT.

Final edit: unslop and technical-writing passes done.

Checks: `checks/inheritance.py` verifies the kept layer indices, QKV slicing, the blocks a naive front slice would keep, the 4/9 width ratio and the LayerNorm example.

Source figures added:
- `tinyclip-fig3.webp`: Figure 3, Wu et al., https://arxiv.org/pdf/2309.12314. Licence: arXiv non-exclusive distribution licence 1.0, not an open licence. Cropped, reproduced with credit.
- `tinyclip-fig4.webp`: Figure 4, Wu et al., https://arxiv.org/pdf/2309.12314. Licence: arXiv non-exclusive distribution licence 1.0, not an open licence. Cropped, reproduced with credit. Panels stacked for phone width.

Strict review (issue #9, 2026-12-30): added an abstract, a core statement and a check section, and replaced loose titles with technical ones. Added a question on cutting one tower. Status moved from done to reviewed, because the sign-off covered the old text.

Figure permissions update (issue #5, Part 5): replaced `tinyclip-fig3.webp` -> `tinyclip-fig3.svg` (Original schematic adapted from Wu et al. (2023), TinyCLIP Figure 3.) No third-party artwork remains for these figures.

- Replaced `figures/inheritance/tinyclip-fig4.webp` with original qualitative SVG `figures/inheritance/tinyclip-fig4.svg` (Wu et al. 2023 Fig. 4 with Table 11 anchors: 8/12 text → 24.0%, 8/12 image → 0.0%; no extracted per-layer series fabricated).
