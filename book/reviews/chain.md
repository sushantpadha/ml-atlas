PASS. Every remaining claim is supported or listed below as minor and unverified.

Checked: the chain rule proof, the counterexample, the two-layer example (both sides of t = 1, input direction (0, 1)), tangent rules, softmax JVP, Jacobian size, operation counts, figure polylines, and the code sample verbatim against `checks/chain.py` (which passes). Baydin et al. PDF pp. 11 and 14 (dual numbers, Clifford 1873, Wengert 1964) in the extracted text; the PyTorch 2.16 `torch.func.jvp` page.

Fixed: the network formula now requires a differentiable loss as well as differentiable layers. The operator-norm bound on a perturbation is now stated as first order and relative to the change where it enters.

Added claims: none.

Unverified (minor): continuity of the partial derivatives near a point implies differentiability there (standard textbook fact, no source opened).

Where to look: no `chain` pack exists. Links and layout were not tested (no `npm run check` or browser run); the figure has not been viewed at 390 px.

Strict review for issue #9 (2026-12-30): read in full against STYLE.md. No claims changed.
