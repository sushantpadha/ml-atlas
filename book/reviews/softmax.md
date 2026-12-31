PASS. Every remaining claim is supported or listed below as minor and unverified.

Checked: the theorems, appendices and worked numbers were rederived, and `checks/softmax.py` passes on CPU. Cited numbers, quotations and theorem conditions were searched in the extracted sources. D2L and the Maddison, Wainwright-Jordan and Kanai papers were opened online. Sampled-softmax, neural-collapse, label-smoothing and unargmaxable figures were compared with their captions.

Fixed:
- Yang et al. controlled for added computation with a mixture of contexts, which the chapter said they had not. Their hypothesis is "difficult (if possible)" to prove, not impossible.
- Blanc and Rendle's "more samples do not help" is about convergence speed.
- Hui and Belkin also changed the learning rate.
- CLIP normalises both sides and applies a learned temperature.
- D2L no longer numbers the softmax section 4.1.
- Soudry's iteration index no longer reuses `t`, the target.

Added claims: the mixture-of-contexts perplexities, 57.55 and 65.98 (Yang et al., table 5).

Unverified, minor: Thurstone, Marschak, Luce, Cox and Theil are reported through McFadden and Cramer. The published proofs behind Soudry, Zhu, Hein, Demeter and the Blanc-Rendle converse were not checked. The ReLU-regions figure was not reopened. Figure reuse licences remain unchecked.

Where to look: the rank section, and the shared ledger, which lacks most of the chapter's cited works.

Strict review for issue #9 (2026-12-30): read in full against STYLE.md. No claims changed.

Figure audit (#5, 2026-12-31): 5 referenced `.webp` figure(s) unresolved (licence unchecked; replace or verify permission). See `docs/figure-audit.md`.

- Figure provenance (#5): replaced `sampled-softmax-bias.webp`, `unargmaxable.webp`, `relu-regions.webp`, `label-smoothing.webp`, and `neural-collapse.webp` with original schematic SVGs.
