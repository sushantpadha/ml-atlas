PASS. Rewritten in the strict review (#9) from its pack: steepest descent for a general norm, descent lemma, finite differences and random directions, corners, limits. Cost and memory of reverse mode stay in `backprop`.

Checked: quadratic example, table of norms, Newton step, units example, difference errors, second moment (n+2) and corner values in `checks/gradients.py`. Pascanu table 2, Ren table 3 and Boyd section 9.4 in the extracted texts.

Read only through the pack: Lemarechal on Cauchy, Martens section 6, Baydin et al. 2022 results, Bolte and Pauwels, Bertoin et al. erratum, Kakade and Lee section 1.

Figures: `finite-difference.webp` is figure 3 of a JMLR article (CC BY 4.0, see the paper's first page). The Boyd and Vandenberghe figure in `public/figures/gradients` is not used; its licence is unconfirmed, so the norm figure is our own.
