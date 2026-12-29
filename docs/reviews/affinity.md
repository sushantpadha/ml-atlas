DRAFTED (needs review): Tier full.

Sources opened: TinyCLIP (arXiv 2309.12314v1) pp. 3-5, sections 3.1 and 4.1, Eqs. 1-3, and pp. 7-8, Table 2. TinyCLIP repo at ad981bf, `clip_soft_loss.py` 55-95 and `train.py` 170-195.

Figures: `two-softmaxes.svg`, ours, computed by `checks/affinity.py` (no third-party image; cites TinyCLIP Fig. 2 for the layout of the loss). Repo code is MIT; the paper figure is not reproduced.

Final edit: unslop and technical-writing passes done.

Checks: `checks/affinity.py` compares the gradient with autograd, the rows and columns, the loss floor, the single-pair case, the up-to-a-constant result and rotation invariance.

Double-check:

- The paper's Eq. 1 sums the directions, the code averages them.
- The `--local-loss` sentence follows from the code by reading; nothing was run.
- "Matching both directions fixes the logits up to a constant" is our derivation.

Source figures added:
- `tinyclip-fig2.webp`: Figure 2, Wu et al., https://arxiv.org/pdf/2309.12314. Licence: arXiv non-exclusive distribution licence 1.0, not an open licence. Cropped, reproduced with credit.
