PASS. Counted the ViT-61M/32 student from its config, 115,382,145 scalars with the token table, and the teacher, 151,277,313. Checked on CPU that autocast leaves parameters and gradients in FP32. The PyTorch AdamW documentation states the extra peak memory of the multi-tensor step. Corrected the score matrix size of the launch script, removed the prediction that the affinity arm must peak higher, and named the shared scale of 50 as a possible confound. The measurement procedure was not run.

Sources opened: Micikevicius et al. (arXiv 1710.03740) pp. 2-3 section 3.1, TinyCLIP Table 2, `src/training/train.py` 173-195.

Figure: `worksheet.svg` is our own, drawn by `checks/experiment.py`. No third-party licence.

Final edit: unslop and technical-writing passes done.

Checks: `checks/experiment.py` verifies the byte counts and the accumulation gradient on a toy model. The measurement pseudocode was not run, and nothing was measured.
