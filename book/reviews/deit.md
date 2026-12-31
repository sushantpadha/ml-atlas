PASS. Redid the single-head optimum, the worked logits and the gradient paths, and read every quoted cell of Table 3 from a rendered page. The one-head identity is stated for unsmoothed labels, and the text now gives the paper's smoothing of 0.1. Defined CE and the one-hot vector, motivated the second token by the single output that forces a compromise, and replaced "appends", since the class token comes first. Table 3 marks the one-head distilled rows as trained without labels while Eqs. 2 and 3 include the label term, so the chapter does not credit the whole two-head gain to the token.

Sources opened: Touvron et al. (arXiv 2012.12877) pp. 6-8, Eqs. 2-3, Figure 2; p. 10 Table 3; teacher choice (RegNetY-16GF).

Source figure: `fig2-token.webp`, Figure 2, from https://arxiv.org/abs/2012.12877. Licence: arXiv non-exclusive distribution licence 1.0 (no reuse licence granted to third parties; embedded with attribution).

Final edit: unslop and technical-writing passes done.

Checks: `checks/deit.py` verifies the worked logits, the one-half optimum of a single head and which parameters each loss reaches.

Strict review (issue #9, 2026-12-30): added an abstract, a core statement and a check section, and replaced loose titles with technical ones.  Status moved from done to reviewed, because the sign-off covered the old text.

Figure permissions update (issue #5, Batch C): replaced `fig2-token.webp` with original schematic SVG `fig2-token.svg` after Touvron et al. (2021), Figure 2. No third-party artwork remains.
