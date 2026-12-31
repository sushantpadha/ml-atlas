PASS. Recomputed the gate probabilities, the product rule for independent gates and the rounding example, and compared Louizos et al. equations 10 to 13 and 16 and TinyCLIP sections 3.2 and 4.1 and Table 1 with the PDFs. Read `l0module.py`, `train.py`, `optimizer.py` and `model.py` at ad981bf. The gate section now explains stretching and clipping before the formula, and the opening says which of the three cases a frozen score measures. The size target is described against the combined prunable parameters, with the omitted feed-forward biases. Code and paper differ as stated: one-sided against signed penalty, multipliers starting at 10 against 0.01, gate learning rate 0.02 against 0.01. The argument about the sign of lambda is ours.

Sources opened:

- concrete (arXiv 1712.01312), pp. 4-6: equations 10-13, 16.
- tiny (arXiv 2309.12314), pp. 4-6: equations 4-8, section 4.1, Table 1.
- Commit ad981bf of https://github.com/wkcn/TinyCLIP, MIT licence (Microsoft). Read `l0module.py`, `train.py`, `optimizer.py`, `params.py` (`--l0lr` default -0.02).

Figure: `gate.svg` is our own, computed by `checks/learned-masks.py`. No third-party artwork or licence.

Checks: `checks/learned-masks.py`, `npm run check` and `npm run browser` passed on the merged chapters.

Source figures:

- `hard-concrete.webp`: Louizos et al., Figure 2, https://arxiv.org/abs/1712.01312. arXiv non-exclusive distribution licence (http://arxiv.org/licenses/nonexclusive-distrib/1.0/).

Strict review (issue #9, 2026-12-30): added an abstract, a core statement and a check section, and replaced loose titles with technical ones. The expected count was derived twice with different symbols. It is now derived once, and the stray equation number is gone. Status moved from done to reviewed, because the sign-off covered the old text.

Figure permissions update (issue #5, Part 5): replaced `hard-concrete.webp` -> `hard-concrete.svg` (Original plot of the stretched concrete and hard-concrete densities and gate curves from Louizos et al. (2017).) No third-party artwork remains for these figures.
