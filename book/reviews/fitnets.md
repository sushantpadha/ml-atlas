PASS. Checked both gradients by index and against autograd, the regressor counts, and the depth limits of section 4.1, Table 4 and the 91.61% CIFAR-10 result against the PDF. The opening now goes from the optimisation obstacle to the hint, and calls the guided layer a middle layer, as the paper does. Added the paper's evidence that joint training failed, which is the reason for two passes, and the equal-stride condition for alignment. The written loss drops the regressor nonlinearity and says so, the 10 and 8 grids are illustrative and labelled so, and the pseudocode was not run.

Sources opened: Romero et al. (arXiv 1412.6550) pp. 3-7, sections 2.1-2.3, algorithm 1, table 4.

Source figure: `fig1-stages.webp`, Figure 1, panels stacked, from https://arxiv.org/abs/1412.6550. Licence: arXiv non-exclusive distribution licence 1.0 (no reuse licence granted to third parties; embedded with attribution).

Final edit: unslop and technical-writing passes done.

Checks: `checks/fitnets.py` checks both gradients against autograd and the regressor parameter counts.

Second opinion (Astra, 2026-12-29), checked and corrected: the failed joint run used class labels as the middle target, not the teacher hint (Romero section 3.1).

Strict review (issue #9, 2026-12-30): added an abstract, a core statement and a check section, and replaced loose titles with technical ones. Added a question on patch grids of different spacing. Status moved from done to reviewed, because the sign-off covered the old text.

Figure permissions update (issue #5, Part 5): replaced `fig1-stages.webp` -> `fig1-stages.svg` (Original schematic adapted from Romero et al. (2014), Figure 1.) No third-party artwork remains for these figures.
