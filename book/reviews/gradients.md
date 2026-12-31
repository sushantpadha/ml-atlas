PASS. Rewritten in the strict review (#9) from its pack: steepest descent for a general norm, descent lemma, finite differences and random directions, corners, limits. Cost and memory of reverse mode stay in `backprop`.

Checked: quadratic example, table of norms, Newton step, units example, difference errors, second moment (n+2) and corner values in `checks/gradients.py`. Pascanu table 2, Ren table 3 and Boyd section 9.4 in the extracted texts.

Read only through the pack: Lemarechal on Cauchy, Martens section 6, Baydin et al. 2022 results, Bolte and Pauwels, Bertoin et al. erratum, Kakade and Lee section 1.

Figures: `finite-difference.webp` is figure 3 of a JMLR article (CC BY 4.0, see the paper's first page). The Boyd and Vandenberghe figure in `public/figures/gradients` is not used; its licence is unconfirmed, so the norm figure is our own.

Figure audit (#5, 2026-12-31): 1 referenced `.webp` figure(s) unresolved (licence unchecked; replace or verify permission); 5 unreferenced `.webp` file(s) in `public/figures/gradients/` (`checkpoint-memory.webp`, `cliff.webp`, `forward-gradient.webp`, `gradient-cost.webp`, `steepest-norms.webp`). See `docs/figure-audit.md`.

Figure audit update (#5, Batch 1): replaced `gradients/finite-difference.webp` with original IEEE-754 computed `finite-difference.svg` (`checks/figures_part0.py`); removed 5 unreferenced `.webp` files in `public/figures/gradients/`.
