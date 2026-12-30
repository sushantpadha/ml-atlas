PASS. Every remaining claim is supported or listed as minor and unverified.

Checked: gradient recurrence, two-sided bound and its limits, path expansion, scalar table, hidden answers (`checks/residual.py` passes). Degradation, early linear shortcuts and shortcut options against He et al. 2015 (pp. 1-6); highway formula and LSTM inspiration against Srivastava et al. (pp. 1-2); Table 1, exact-sum conditions and pre-activation against He et al. 2016 (pp. 3-9); path-length experiment against Veit et al. (pp. 6-7).

Fixed: the recurrent-network answer now requires a loss on the final state only; the Veit estimate now states its dataset and that it ignores cancellation; "skips are not the only way" now cites Xiao et al.

Added claims: Xiao et al. 10,000-layer tanh CNNs without skips or normalisation (abstract and p. 8).

Unverified (minor): the ResNet paper's cited early-MLP works themselves were not opened.

Where to look: `book/sources.json` and the `residual` source list in `src/graph.ts` are missing; the coordinator has to add them.

Strict review for issue #9 (2026-12-30): read in full. The hidden questions now have their own "Check yourself" section. No claims changed.
