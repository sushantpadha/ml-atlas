PASS. Verified Eqs. 1 to 5, Algorithm 1, the schedules, Figure 6 and the Appendix D ablations of the teacher temperature and centre rate against the PDF. Recomputed both collapse examples. The opening now says why an average of past students can teach, and the centring section states its idea before the formula. Added the ratio of score gaps implied by the two temperatures, and the settings at which the paper's own runs collapse. The paper reads zero KL as collapse; a confident, image-specific match also has zero KL, so the batch-mean check (ours) stays.

Sources opened: Caron et al. (arXiv 2104.14294) pp. 3-4, Eqs. 1-4, Algorithm 1; section 3.2 and p. 7 for temperature settings; Figure 6 table; p. 9 section 5.3, Eq. 5.

Figure: `edges.svg`, allowed teacher-student pairs for two global and two local views. Our own SVG, computed or drawn by `checks/dino.py --figures`. No third-party artwork, so no third-party licence applies.

Checks: `checks/dino.py` verifies both collapse examples, centre convergence, term counts and the loss sample.

Source figures: `fig1-attention.webp` (Figure 1, rearranged) and `fig2-self-distillation.webp` (Figure 2), from https://arxiv.org/abs/2104.14294. Licence: CC BY 4.0.

Second opinion (Astra, 2026-12-29), checked and corrected: the teacher-quality claim is a plausible reason, not a necessary condition.

Strict review (issue #9, 2026-12-30): added an abstract, a core statement and a check section, and replaced loose titles with technical ones. Added the main ImageNet results (section 4.1, Table 2), which the page had omitted. Status moved from done to reviewed, because the sign-off covered the old text.

Figure provenance (issue #5, Part 4 batch 1, 2026-12-31): Verified Caron et al. (2021, arXiv:2104.14294) is licensed under CC BY 4.0; retained `fig1-attention.webp` and `fig2-self-distillation.webp` with explicit CC BY 4.0 attribution in captions.
