PASS: every remaining claim is supported or listed below as minor and unverified.

Checked: the chain derivative, slope table, sigmoid bound, fixed-point numbers, output cancellation, dead-unit argument, soft-threshold identity and the three hidden answers. `checks/activations.py` passes. Compared with the source texts: LeCun et al. p. 13, Glorot and Bengio p. 3, Glorot et al. pp. 2 and 4, Nair and Hinton, the GELU paper, Murphy PDF pp. 479-483.

Fixed: the ReLU sign argument needs a nonzero input to the layer; "mean zero" for tanh needs preactivations symmetric about zero; "ReLU is a reasonable first choice" now rests on Murphy's "most common"; SiLU is credited to the GELU paper's text.

Added claims: ReLU is the most common hidden activation (Murphy, section 13.4.3).

Unverified (minor): He et al. p. 2 on PReLU and Shazeer's SwiGLU were not reopened here (the latter has no citation; the linked chapter owns it). The Murphy link is the book's landing page.

Where to look: the history paragraph and the choice table. There is no figure, within the satellite length. `npm run check` was not run.

Strict review for issue #9 (2026-12-30): read in full. The hidden questions now have their own "Check yourself" section. No claims changed.
