DRAFTED (needs review): Tier full.

Sources opened: Micikevicius et al. (arXiv 1710.03740) pp. 2-3 section 3.1, TinyCLIP Table 2, `src/training/train.py` 173-195.

Figure: `worksheet.svg` is our own, drawn by `checks/experiment.py`. No third-party licence.

Final edit: unslop and technical-writing passes done.

Checks: `checks/experiment.py` verifies the byte counts and the accumulation gradient on a toy model. The measurement pseudocode was not run; nothing was measured. No browser pass.

Double-check: statements that autocast leaves parameter dtype unchanged, that the multi-tensor AdamW path allocates temporaries, and the student example (61M + 29M + 25.3M token table) rest on PyTorch behaviour and our count, not on an opened source.
