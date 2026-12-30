PASS. Every remaining claim is supported or listed below as minor and unverified.

Checked: every number, both derivations, the figure and table values (`python3 checks/recipe.py` passed); Bishop sections 1.1 and 1.5.5; Karpathy 2019 for the first-loss and single-batch tests; Christiano et al. 2017 for comparisons against scores.

Fixed: "every method" and "every classifier" narrowed; the claim about random search replaced by a p^n argument with its independence assumption; a low first loss no longer diagnosed as leakage alone; the batch-average and memorisation claims narrowed; prose rewritten to STYLE.

Added claims: abstract and core statement; the exact form L(w) = 1 + 14/3 (w-2)^2.

Unverified (minor): the table's loss for each method is standard and its home chapter owns it. Dive into Deep Learning 3.1 was checked against the repository source.

Where to look: tier is full in `src/graph.ts`, but the old plan folds this page into `generalisation`, so it stays at satellite length.

Strict review for issue #9 (2026-12-30): read in full. The opening states the prediction problem before the example, and invented scenery is gone.
