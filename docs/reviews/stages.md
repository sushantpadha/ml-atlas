DRAFTED (needs review): Tier full.

Sources opened: TinyCLIP pp. 4-5 (section 3.3, Algorithm 1, section 4.1) and p. 8, Table 6. Repo `script/auto_weight_inherit_{100to75,75to50,50to25}.sh`.

Figures: `schedule.svg`, ours, from `checks/stages.py`; epochs from section 4.1, ramp widths not to scale. Paper figures are not reproduced.

Final edit: unslop and technical-writing passes done.

Checks: `checks/stages.py` verifies the removed fractions, the assumed cost model and the steps per epoch.

Double-check:

- The cost model (teacher cost t, student cost proportional to retained size) is an assumption stated in the text.
- Algorithm 1's footnote labels q = 1 - i*25% as a compression rate; we describe retained size instead.
- The steps-per-epoch figure uses the scripts' batch, which the paper does not state for its own runs.

Source figures added:
- `tinyclip-fig6.webp`: Figure 6, Wu et al., https://arxiv.org/pdf/2309.12314. Licence: arXiv non-exclusive distribution licence 1.0, not an open licence. Cropped, reproduced with credit.
