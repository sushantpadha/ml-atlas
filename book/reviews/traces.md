PASS. Compared Eqs. 1 to 5 and Tables 1 and 2 with the PDF and recomputed the table differences, the room example and the token counts. Finetuning in Table 2 uses ground-truth labels by the definition in section 4.1. The opening now separates a rationale as input, which some model must write at test time, from a rationale as a second target. Added why concatenation can carry a rationale error into the answer (our argument). The 30 and 2 token counts, the wrong step 11+15=26 and the audit are ours; the room problem is the paper's, page 2.

Sources opened: Hsieh et al., https://arxiv.org/pdf/2305.02301, pp. 3-5 (section 3, Eqs. 1-4) and p. 9 (Eq. 5, Tables 1 and 2). Read from the PDF.

Figure: `graphs.svg` is ours, computed by `checks/traces.py`. Original artwork, no third-party licence.

Checks: `checks/traces.py` verifies the worked arithmetic, the token counts and the Table 2 differences. `npm run check` passes. The browser checks passed at 390 and 1440 px in both themes.

Source figure: `fig2-two-tasks.webp`, Figure 2, lower half, rearranged, from https://arxiv.org/abs/2305.02301. Licence: arXiv non-exclusive distribution licence 1.0 (no reuse licence granted to third parties; embedded with attribution).

Strict review (issue #9, 2026-12-30): added an abstract, a core statement and a check section, and replaced loose titles with technical ones.  Status moved from done to reviewed, because the sign-off covered the old text.

Figure permissions update (issue #5, Part 5): replaced `fig2-two-tasks.webp` -> `fig2-two-tasks.svg` (Original schematic adapted from Hsieh et al. (2023), Figure 2.) No third-party artwork remains for these figures.
