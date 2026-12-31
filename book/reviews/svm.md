PASS. The independent Opus check agreed with the hull proof, the two certificates, the leave-one-out argument, the dual and the seven-point calculation. I checked the examples on CPU in `checks/svm.py`. The cap, deletion, duplicate, shifted intercept and conditional risk checks use exact optima in place of the old grid over intercepts.

I checked the 1960s account against [Royal Holloway](https://cml.rhul.ac.uk/svm.html), the 1964 and 1992 attributions against Cortes and Vapnik, and the slack history and losses against Bishop, sections 7.1 to 7.1.2. The earlier findings files had no SVM entry. I dropped the unsupported claim about the pre-deep-learning standard and retained the comparison to hard negative selection. The story and its revision prompt now use class labels.

Opus caught the reversed line styles in figure 2. I inspected the crop, corrected the description and restored our six-point plot. Appendix A.2 on p. 295 explicitly gives the linear case and identifies squared total slack as the experimental penalty. I clarified both, restored degrees four and five, and distinguished the authors' measured binary fractions from the expected error bound. I checked homogeneous separation and logarithmic margin convergence against [Soudry et al.](https://jmlr.org/papers/volume19/18-188/18-188.pdf), theorems 3 and 5. I added dense training cost and a section on limits. The old plot and revision calculation retain the same coordinates.

[Support-Vector Networks](https://homepages.math.uic.edu/~lreyzin/papers/cortes95.pdf) supplies figures 2, 5 and 7 on printed pages 275, 286 and 289. The PDF credits copyright to Kluwer Academic Publishers, 1995. No open reuse licence appears in this copy. These crops are for private review. The coordinate plot is ours.

The Sonnet dossier flagged contradictory USPS separability claims. I checked p. 149 of Boser et al. and p. 288 of Cortes and Vapnik and left the discrepancy open. I found no controlled hard versus soft comparison in either. I checked the built chapter at 390 and 1440 pixels and split two wide equations.

Strict review (issue #9, 2026-12-30): meets the bar for argument and history. Added a core statement and the questions the chapter answers, and replaced loose titles with technical ones. The conditional label probability is now pi, since eta is the step size in the same chapter. Status moved from done to reviewed, because the text changed.

Figure audit (#5, 2026-12-31): 3 referenced `.webp` figure(s) unresolved (licence unchecked; replace or verify permission). See `docs/figure-audit.md`.

Figure replacement (#5, 2026-12-31): Replaced all 3 referenced `.webp` figures (`margin.webp`, `quadratic.webp`, `errors.webp`) with original own-work SVG schematics (`margin.svg`, `quadratic.svg`, `errors.svg`). Captions updated to credit own work after Cortes and Vapnik (1995). All numerical claims in prose preserved.
