PASS. Checked TinyCLIP Eqs. 1 to 3, section 4.1, Table 2, supplement Figure 7 and Table 10, and the loss code at ad981bf. Recomputed the worked example, its gradient and the shift result. The paper sums the two directions and the code averages them. The opening now says what the hard loss discards. Logit derivatives are separated from encoder updates, and the temperature sweep and hard-loss ablation are included. The student's scale is reset to 50 after its first step, which the chapter leaves out. The --local-loss sentence was confirmed by reading the code.

Sources opened: TinyCLIP (arXiv 2309.12314v1) pp. 3-5, sections 3.1 and 4.1, Eqs. 1-3, and pp. 7-8, Table 2. Supplement pp. 1-2, Figure 7 and Table 10. TinyCLIP repo at ad981bf, `clip_soft_loss.py` 55-95 and `train.py` 170-195.

Figures: `two-softmaxes.svg`, ours, computed by `checks/affinity.py` (no third-party image; cites TinyCLIP Fig. 2 for the layout of the loss). Repo code is MIT.

Final edit: unslop and technical-writing passes done.

Checks: `checks/affinity.py` compares the gradient with autograd, the rows and columns, the loss floor, the single-pair case, the up-to-a-constant result, rotation invariance and scores that move against their own derivative under shared encoders.

Source figures added:
- `tinyclip-fig2.webp`: Figure 2, Wu et al., https://arxiv.org/pdf/2309.12314. Licence: arXiv non-exclusive distribution licence 1.0, not an open licence. Cropped, reproduced with credit.
