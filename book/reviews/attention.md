PASS: Tier full. Astra drafted the chapter, Opus checked it and Sonnet extended it.

Findings are in `library/other/findings/pilot-attention.md`, their settlement in `pilot-attention-fixes-applied.md`. They added credit for the null-space and rank arguments, the training-length qualification, the alignment evidence and a section on limits.

`checks/attention.py` covers the examples, identities, length scaling, dilution and the cubic contraction.

Source figures:

- `alignment.webp` and `length.webp`: https://arxiv.org/abs/1409.0473, licence unknown (arXiv non-exclusive distribution only).
- `head.webp`: https://arxiv.org/abs/1706.03762, no open licence; the PDF lets Google's figures be reproduced in journalistic or scholarly works with attribution.
- `dispersion.webp`: https://arxiv.org/abs/2410.01104, CC BY 4.0.

Browser tests and screenshots were not run.

Strict review (issue #9, 2026-12-30): added a core statement and the questions the chapter answers, replaced question titles with technical ones, and renamed the constant in the rank-collapse bound, which clashed with the score gap. The mathematics is unchanged. Status moved from done to reviewed, because the sign-off covered the old text.

## Figures (issue #5, Part 3)

- `alignment.svg`: own-work schematic replacing `alignment.webp` (Bahdanau et al. 2014, arXiv:1409.0473 fig. 3a).
- `head.svg`: own-work schematic replacing `head.webp` (Vaswani et al. 2017, arXiv:1706.03762 fig. 2 left).
- `length.svg`: own-work schematic replacing `length.webp` (Bahdanau et al. 2014, arXiv:1409.0473 fig. 2).
- `dispersion.webp`: kept; CC BY 4.0 cited in caption (Veličković et al. 2025, arXiv:2410.01104 fig. 2).
