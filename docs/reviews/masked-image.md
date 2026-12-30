DRAFTED (awaiting review): Short tier, satellite of `representation`. About 2,000 words of body prose by a rough count that includes inline math, at the top of the satellite range.

Numbers checked against `.sources/packs/masked-image.md` on 2026-12-30. The cited papers were not reopened.

Checks run: `checks/masked-image.py` recomputes the operation counts, the neighbour probabilities, the bit example, the permutation and the grid figure.

Double-check:

- The colour comparison with two-view methods, the advice for spectrograms and the working rule are reasoning without an experiment.
- LeCun (1987) and Gallinari et al. (1987) are credited through Vincent et al. BYOL and SimCLR cropping results are quoted through He et al.
- That a constant encoder is not optimal does not show that features are useful. No source read here proves that step.
- The pack's optional masking slider was not built. The grid figure is one seeded draw.

Style check (issue #9, 2026-12-30): the abstract said a constant encoder loses whenever visible patches are informative, which the appendix disproves. It now names the conditional mean. The symbol m had three meanings and keeps one. Removed a trivial gradient example.
