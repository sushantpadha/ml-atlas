PASS: every remaining claim is supported by an opened source, derived in the chapter or computed in `checks/metric-learning.py`, apart from the minor items under Unverified. Tier standard.

Checked: Weinberger and Saul sections 2 to 3 and the benchmark table; Schroff et al. sections 1, 3 and 5; Xing et al. 2002; Chopra et al. 2005, introduction; Hermans et al. 2017; Musgrave et al. 2020, abstract and conclusion; the figure. `python3 checks/metric-learning.py` passed.

Fixed: FaceNet's 99.63% needs the extra face alignment (98.87% without); a thousand photos do not give almost a billion valid triplets; a softmax classifier's difficulty with new identities is in its output layer.

Added claims: history, convexity in M, margin scaling, gradient directions, batch-hard sampling, softmax loss and its hinge limit, evaluation practice, one new question. The derivations are tested in the check script.

Unverified: Goldberger et al. is cited through Weinberger and Saul. The Chopra et al. text was read from the local copy; its URL did not answer on 2026-12-30.

Not run: `npm run check` and the browser check (build excluded from this task).

Where to look: the new `history` and `evaluate` sections and the softmax limit in `today`.

Strict review for issue #9 (2026-12-30): read in full against STYLE.md. No claims changed.
