PASS: every remaining claim is supported or listed below as minor and unverified.

Checked: Propositions 1 to 3, Theorem 1, the backward argument, the residual and fluctuation algebra, the correlation expansion, both appendix variances and the hidden answers. Compared the cited results and tables with the extracted sources (and the 1986 quotation with the page image). `checks/initialisation.py` passes and now reproduces the quoted simulations; it takes about a minute on CPU.

Fixed: signal factors do not compound for every activation; the all-zero case also needs zero hidden biases; the 0.06 GELU figure and the sigmoid critical point gained their conditions; Lu et al.'s bound needs symmetric weights; Saxe compares with uniform, not Gaussian, weights; tanh isometry needs orthogonal weights; Yang's example, the batch-norm theorem, the fluctuation bound, Hanin's second moment, Fixup, Veit's page and Hochreiter's credit were corrected. Six simulated numbers were replaced by values the check reproduces (tanh ratios, residual table, ReLU largest singular values, one Yang mean).

Added claims: a 20-layer ResNet reached 91.25% on CIFAR-10 (He et al., table 6); Murphy and LeCun support the working rule.

Unverified (minor): proofs in Yang, Hanin and Nica and Pennington were not checked line by line; the He 2016 identity-mapping citation was not reread; figure licences are unverified; many cited URLs have no `sources.json` entry.

Where to look: the activation table's GELU row (2/n is by analogy), the tables at 390 px. `npm run check` was not run.

Strict review for issue #9 (2026-12-30): read in full; propositions 1 to 3, the tables of factors and the appendices rechecked. "Check yourself" is now its own section. Figures from He, Schoenholz, Hanin and Rolnick, and Pennington are under the arXiv non-exclusive licence. The Glorot and Bengio licence was not looked up.

Figure provenance (issue #5, Part 2, 2026-12-31): Replaced all 6 unresolved `.webp` figures (`glorot-gradients`, `trainable-depth`, `width-depth`, `isometry-training`, `he-depth`, `degradation`) with original SVG schematic diagrams (`.svg`); old `.webp` files moved to Trash.
