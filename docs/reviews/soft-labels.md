PASS. Checked the probabilities, both temperature limits, the entropy plus KL split and Hinton et al.'s MNIST counts (67, 146 and 74 errors at T = 20, section 3) against the PDF. The temperature now has a reason before its formula, the two opposing effects of raising it are stated together, and exact matching at one temperature is shown to imply matching at all.

Sources opened: Hinton et al. (arXiv 1503.02531) pp. 1-4, sections 2 and 3, read from the PDF.

Figure: `wrong-classes.svg` is our own, computed by `checks/soft-labels.py`. No third-party artwork or licence.

Final edit: unslop and technical-writing passes done.

Checks: `checks/soft-labels.py` verifies the probabilities, the log-ratio identity, the entropy plus KL split and both temperature limits.

Source figure: none added. Hinton et al. (https://arxiv.org/abs/1503.02531) has no figures, and ours plots computed values.

Second opinion (Astra, 2026-12-29), checked and corrected: 0.9465 rounds to 0.946.
