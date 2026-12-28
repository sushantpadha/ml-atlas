DRAFTED (needs Astra verification): Tier standard.

Sources opened on 2026-12-29: Micikevicius et al. section 3.2 and the text on Figure 2b (web fetch, short quotes), the GradScaler docstring and constructor in the installed PyTorch 2.16.

Checks run: python3 checks/loss-scaling.py passed, npm run check passed.

Checks not run: npm run browser. It needs Chrome, which this machine lacks.

Untested GPU code: none in the chapter. GradScaler was only constructed on a CPU to read its defaults.

Double-check:

- The 5% figure describes one model in the paper. The chapter says one network.
- The paper leaves dynamic scaling as future work. The halving and doubling rule is described from PyTorch.
- The figure shows an invented range of gradients and says so.
