PASS. Every remaining claim is supported, apart from the minor unverified points below.

Checked: recursion (1), the floor c eta/(2 - eta), the counts 373 and 25 + 146, the geometric-product bound, the greedy minimiser and closed form, all seven table rows, Shallue et al. p. 15, the cosine equation in SGDR, the Robbins and Monro step conditions, and the PyTorch 2.15 scheduler page.

Fixed: the floor bound now states smoothness and the step cap, the variance is "at most" sigma^2/B, and the sentence on the stalled iterate states the distance kept.

Added claims: every decaying schedule in the table is at least twice the optimum (now asserted in the check script; exponential is only just above).

Unverified: the original root-finding proof and the network experiments were not reproduced. The convergence proof is owned by the SGD chapter.

Where to look: the schedule table.

Strict review for issue #9 (2026-12-30): read in full. The hidden questions now have their own "Check yourself" section. No claims changed.
