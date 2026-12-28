DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: DeepSeek-R1 version 2 on rewards, stages, results, costs and distillation, s1 on data, training cost and budget forcing, DeepSeek-V3 table 1, Liu et al. on base models.

Checks run: python3 checks/r1-generation.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure is a two column table with long cells.

Double-check:

- Lab versus estimate. The scores for o1 in this chapter were measured by DeepSeek. The dollar figure is DeepSeek's calculation at an assumed 2 dollars per hour.
- The 77.9 percent comes from version 2 of the paper. Version 1 is often quoted with 71.0 percent for R1-Zero.
- The two runs on 512 GPUs for 198 and 80 hours give 142 thousand hours. The paper's total of 147 thousand includes further work.
- The explanation of why checking habits spread is ours and simplified.
- The claim that signs of self-checking appear in base models is from Liu et al. They report it for nearly all base models they examined, DeepSeek-V3-Base included.
- The table shortens the paper's stage names.
