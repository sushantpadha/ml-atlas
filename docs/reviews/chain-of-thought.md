DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Wei et al. result tables and ablations, Turpin et al. abstract.

Checks run: python3 checks/chain-of-thought.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure is a three column table.

Double-check:

- The ablations were run on LaMDA 137B and not on PaLM 540B. The chapter says for these models.
- Later work trained small models to use filler tokens on some parallel tasks (Pfau et al. 2024). The prediction prompt is worded for the original test only.
- The count of 1600 layers is an upper limit on sequential depth. It ignores that information between tokens passes through attention from earlier layers.
- The 36 percent drop is the largest over 13 tasks with GPT-3.5 and Claude 1.0.
- The remark that working sometimes hurts on simple lookups has no citation.
