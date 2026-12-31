PASS. Checked TinyCLIP section 3.3, Algorithm 1, section 4.1, Table 6, Figure 6, supplement Table 8 and the three scripts. Recomputed every cost. The supplement does state the paper's batch, 32,768, so mask learning takes a quarter of an epoch and not 6%. The assumed teacher cost now follows from its size and from running forward only. Mask-learning steps are described by what they compute, with no claim about their measured time. Algorithm 1's footnote writes q = 1 - i*25% for a compression rate. The chapter uses retained size.

Sources opened: TinyCLIP pp. 4-5 (section 3.3, Algorithm 1, section 4.1) and p. 8, Table 6. Supplement p. 1, Table 8. Repo `script/auto_weight_inherit_{100to75,75to50,50to25}.sh`.

Figures: `schedule.svg`, ours, from `checks/stages.py`; epochs from section 4.1, ramp widths not to scale.

Final edit: unslop and technical-writing passes done.

Checks: `checks/stages.py` verifies the removed fractions, the assumed cost model and the steps per epoch.

Source figures added:
- `tinyclip-fig6.webp`: Figure 6, Wu et al., https://arxiv.org/pdf/2309.12314. Licence: arXiv non-exclusive distribution licence 1.0, not an open licence. Cropped, reproduced with credit.

Strict review (issue #9, 2026-12-30): added an abstract, a core statement and a check section, and replaced loose titles with technical ones.  Status moved from done to reviewed, because the sign-off covered the old text.

- Replaced `figures/stages/tinyclip-fig6.webp` with original qualitative SVG `figures/stages/tinyclip-fig6.svg` (Wu et al. 2023 Fig. 6; no extracted GPU-day series fabricated).
