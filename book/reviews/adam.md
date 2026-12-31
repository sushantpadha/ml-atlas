PASS. Every remaining claim is supported or listed below as minor and unverified.

Checked. Equations and proofs by hand (step bound and sharpness, both counterexamples, AMSGrad bound, preconditioned decay, heavy-ball reduction, RAdam delta method). Numbers by `checks/adam.py`. Cited claims against the extracted texts of the papers, the Hinton slides, Murphy p. 296 and 301 and the PyTorch source. Figure captions against the images.

Fixed.

- RMSProp: the slides start from Rprop on mini-batches, not from AdaGrad or a changing loss surface.
- Reddi et al.: the statement for any beta1 < sqrt(beta2) is Theorems 2 and 3, not 1.
- Zhang et al. Theorem 3.1: the minimum starts at epoch k_m.
- AdamW: the 15% figure is for 1800 epochs at the default rate (p. 8), not from the abstract. PyTorch's coefficient converts with the unscheduled rate.
- Xiong et al. prove upper bounds on last-layer gradients, not that they are large.
- Kosson et al.: the run without the two causes uses a sign-based optimiser.
- Decay table: AdamW after 1000 steps is 0.9900, not 0.9901.
- Conditions added for invariance (epsilon = 0), the AdaGrad limit, the silent coordinate and the expected AdaGrad bound.
- Tuning order "eta first" had no source and was removed.
- The check now asserts the quadratic step counts and the decay table.

Added claims. None beyond citations for Lion (Kosson p. 4), ADOPT (Murphy p. 301) and the beta2 advice (Choi; Zhang p. 3).

Unverified, minor. Hanson and Pratt 1988 was not opened and is credited as AdamW's authors credit it. NadamW as AdamW with Nesterov momentum was not checked against Dozat. "Adam or AdamW is the usual choice for Transformers" rests on the papers' own statements, not a survey. `npm run check` was not run.

Where to look. Figures are crops from the source PDFs, for private review unless a licence is confirmed: `adam-vs-amsgrad` (Reddi fig. 1), `decay-grid` (Loshchilov and Hutter fig. 2), `warmup-gpt2` (Kosson fig. 1), `rare-classes` (Kunstner fig. 1c-d), `adaptive-generalisation` (Wilson fig. 1), `tuning-ranking` (Choi fig. 3).

Strict review for issue #9 (2026-12-30): read in full, no changes to the text. All six figures come from papers under the arXiv non-exclusive licence, which grants readers no reuse right.

Figure audit (#5, 2026-12-31): 6 referenced `.webp` figure(s) unresolved (licence unchecked; replace or verify permission). See `docs/figure-audit.md`.
