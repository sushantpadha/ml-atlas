PASS: every remaining claim is supported by an opened source, derived in the chapter or computed in `checks/nearest-neighbours.py`, apart from the minor items under Unverified. Tier standard.

Checked: Cover and Hart 1967, abstract, introduction and theorem statements; Khandelwal et al. sections 2 to 4; Bishop section 2.5.2; Hastie, Tibshirani and Friedman sections 2.5, 13.3 and 13.5; Beyer et al. 1999, abstract and introduction; the figure. `python3 checks/nearest-neighbours.py` passed.

Fixed: the Cover and Hart bound is "at most twice" and has conditions; a wingspan gap does not outweigh "any" weight difference; the language model memory holds tokens; a learned embedding gives good neighbours only if related inputs are close there.

Added claims: history, decision regions, theorem with proof and convergence appendix, multiclass bound, admissibility, standardisation, tangent distance, interpolation with the network, condensing, dimension, one new question.

Unverified: Fix and Hodges is cited through Cover and Hart, Simard et al. and Hart 1968 through Hastie et al. The multiclass bound's derivation is not on the page. That images lie near a low-dimensional set is an assumption, stated as one.

Not run: `npm run check` and the browser check (build excluded from this task).

Where to look: the new `history`, `cost` and `appendix-proof` sections.

Strict review for issue #9 (2026-12-30): read in full against STYLE.md. No claims changed.
