DRAFTED (needs review): Tier full.

Sources opened: TinyCLIP pp. 3-4 (section 3.2, Fig. 3, Eqs. 4-5) and pp. 7-8 (Tables 3-4, Figs. 4-5). Repo `weight_inherit.py` 50-135, `model.py` 137-206 and 645-660, `l0module.py`.

Figures: `slices.svg`, ours, schematic, from `checks/inheritance.py`. Repo code is MIT; paper figures are not reproduced.

Final edit: unslop and technical-writing passes done.

Checks: `checks/inheritance.py` verifies the kept layer indices, QKV slicing, the 4/9 width ratio and the LayerNorm example.

Double-check:

- The paper says "uniformly selecting"; the code keeps the first L layers when L does not divide D in the needed way. The chapter states the code's behaviour.
- The 37.8 / 54.0 / 54.9 and Table 4 numbers are one-epoch ablations.

Source figures added:
- `tinyclip-fig3.webp`: Figure 3, Wu et al., https://arxiv.org/pdf/2309.12314. Licence: arXiv non-exclusive distribution licence 1.0, not an open licence. Cropped, reproduced with credit.
- `tinyclip-fig4.webp`: Figure 4, Wu et al., https://arxiv.org/pdf/2309.12314. Licence: arXiv non-exclusive distribution licence 1.0, not an open licence. Cropped, reproduced with credit. Panels stacked for phone width.
