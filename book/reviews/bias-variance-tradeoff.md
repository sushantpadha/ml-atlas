PASS. Tier standard, written at satellite length.

Checked: every number of the simulation in `checks/bias-variance-tradeoff.py`; Bishop section 3.2 and figure 3.6.

Fixed: lines agree only nearly; the diagnosis heuristic now allows for noise; the claim about policy gradient engineering is narrowed to the baseline fact. Removed the darts analogy and the crews framing.

Added: abstract, core statement, least squares variance derivation, nearest-neighbour and ridge terms, correlated averaging (the last two asserted in the script), the 0-1 loss caveat, Bishop's figure and one question.

Also checked: Hastie et al. equation 7.10 and section 7.3.1.

Unverified (minor): The random forest remark has no source. Figure licence unchecked.

Where to look: `split`, the new figure at 390 px (no browser check, no build). `book/exercises/bias-variance-tradeoff.yaml` still says "crews" and "soundings".

Strict review for issue #9 (2026-12-30): read in full. The hidden questions now have their own "Check yourself" section. No claims changed.

- Figure provenance (#5): replaced `generalisation/bias-variance.webp` with an original computed ridge bias-variance SVG.
