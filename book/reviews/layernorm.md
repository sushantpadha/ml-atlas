PASS. Every remaining claim is supported or listed as minor and unverified.

Checked: definition, axis example, Jacobian and spectrum, VJPs, matrix invariances, epsilon identity, pre-LN scale and shift symmetry, hidden answers (`checks/layernorm.py` passes). Ba et al. (eq. 3, sections 3, 5.1, 6, 6.7, tables 1-2), Wu and He (section 3.1, table 1), Zhu et al. (fig. 4, tables 1 and 7), Dong et al. section 3.3, Santurkar et al. abstract.

Fixed: the derivative with epsilon is now derived on the page, because `batchnorm` is unwritten; the effective step size has its one-line reason; "a large spread is compressed" holds only relatively; the rank-collapse sentence now states what follows and what Dong et al.'s column statistics do not cover; the unsupported remark that most tests used batch normalisation on image classifiers is removed; the check now asserts the two logit thresholds.

Added claims: gradient scaling under weight rescaling (checked); equal rows stay equal (by definition); Santurkar et al.'s rejection of the covariate-shift explanation.

Unverified (minor): PyTorch defaults were checked by the script for epsilon and train/eval agreement only. The radial-projection derivation and writer-scaling proposition are our own.

Where to look: links to `batchnorm` point to an unwritten chapter. Sources for Wu and He, Zhu et al. and Santurkar et al. are missing from `book/sources.json`. Both figures are credited quotations without obtained permission.

Strict review for issue #9 (2026-12-30): read in full. The hidden questions now have their own "Check yourself" section. No claims changed.

Figure provenance (issue #5, Part 2, 2026-12-31): Replaced `batchnorm/axes.webp` and `layernorm/token-lines.webp` with original SVG schematic diagrams (`batchnorm/axes.svg`, `layernorm/token-lines.svg`); old `.webp` files and 5 unreferenced `batchnorm/*.webp` assets (`batch-size`, `landscape`, `mnist-percentiles`, `noisy-bn`, `norm-equilibrium`) moved to Trash.
