DRAFTED (needs review): Tier full.

Sources opened: Romero et al. (arXiv 1412.6550) pp. 3-7, sections 2.1-2.3, algorithm 1, table 4.

Figure: `two-passes.svg` is our own, redrawn after figure 1 and algorithm 1 of the paper. No third-party artwork copied.

Final edit: unslop and technical-writing passes done.

Checks: `checks/fitnets.py` checks both gradients against autograd and the regressor parameter counts.

Double-check:

- The chapter drops the regressor nonlinearity from the written loss and says so.
- The 10/8 grid sizes are illustrative, not from the paper.
- The pseudocode was not run.
