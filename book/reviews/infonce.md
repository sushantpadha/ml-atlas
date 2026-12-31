PASS: Tier full. Astra drafted the chapter, Opus checked it and Sonnet extended it.

Opus found no wrong proofs or misquoted numbers, and raised 11 points. All were addressed: Tschannen's batch size, ceiling and adversarial encoder; measured tests of list length (Poole, He, Ash); limits, open questions and missing variants; NCA and instance discrimination as precedents; dependent pairs; Poole's reversed roles; and wording and notation fixes.

The shuffling argument in `limits` is credited to Saunshi et al. 2022, lemma 4.1.

Figures. arXiv licence means the non-exclusive distribution licence; no reuse licence is stated beyond it.

- `prediction.webp`, `horizon.webp`: https://arxiv.org/pdf/1807.03748, arXiv licence
- `bias-batch.webp`: https://arxiv.org/pdf/1905.06922, arXiv licence
- `moco-negatives.webp`: https://arxiv.org/pdf/1911.05722, arXiv licence
- `invertible.webp`: https://arxiv.org/pdf/1907.13625, arXiv licence
- `posterior.svg`: ours, from `checks/infonce.py`

`checks/infonce.py` checks the Bayes posterior, loss bound, convexity step, Gaussian ratio variance, quoted arithmetic, debiasing identity and E[r] ≥ e^I.

Strict review (issue #9, 2026-12-30): added a core statement with its sampling condition and replaced four loose titles. No change to the argument.

Figure provenance (issue #5, Part 4 batch 2, 2026-12-31): Replaced `infonce/prediction.webp` and `infonce/horizon.webp` with original schematic SVGs; old `.webp` files moved to Trash.
