PASS. Verified the mean-target identity, the mixup rule, Table 1 and the quoted statements of sections 3.1 to 3.3 against the PDF. Table 1 is function matching: its 82.31 and 80.49 recur as FunMatch in section 3.2 and Table 2. The opening now says why mismatched views look harmless and why a shared view makes every crop a valid comparison. Added the Flowers102 evidence and the size of a target store, which replaces a caching remark that contradicted the fixed-target result.

Sources opened: Beyer et al. (arXiv 2106.05237) pp. 4-7, sections 3.1.1-3.3, Table 1, Figures 3-5; mixup description p. 3.

Source figure: `fig2-designs.webp`, Figure 2, rearranged 2 by 2, from https://arxiv.org/abs/2106.05237. Licence: arXiv non-exclusive distribution licence 1.0 (no reuse licence granted to third parties; embedded with attribution).

Checks: `checks/patient.py` verifies the linearity identity and the mean-target optimum.

Second opinion (Astra, 2026-12-29), checked and corrected: longer training can also help on fixed targets.

Strict review (issue #9, 2026-12-30): added an abstract, a core statement and a check section, and replaced loose titles with technical ones. Added a question on hidden context. Status moved from done to reviewed, because the sign-off covered the old text.

Figure permissions update (issue #5, Part 5): replaced `fig2-designs.webp` -> `fig2-designs.svg` (Original schematic adapted from Beyer et al. (2021), Figure 2.) No third-party artwork remains for these figures.
