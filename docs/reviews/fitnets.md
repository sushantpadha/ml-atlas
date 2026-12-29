DRAFTED (needs review): Tier full.

Sources opened: Romero et al. (arXiv 1412.6550) pp. 3-7, sections 2.1-2.3, algorithm 1, table 4.

Source figure: `fig1-stages.webp`, Figure 1, panels stacked, from https://arxiv.org/abs/1412.6550. Licence: arXiv non-exclusive distribution licence 1.0 (no reuse licence granted to third parties; embedded with attribution).

Final edit: unslop and technical-writing passes done.

Checks: `checks/fitnets.py` checks both gradients against autograd and the regressor parameter counts.

Double-check:

- The chapter drops the regressor nonlinearity from the written loss and says so.
- The 10/8 grid sizes are illustrative, not from the paper.
- The pseudocode was not run.
