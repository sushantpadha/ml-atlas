PASS. Redid the identity and the three-class numbers. Read Table 5 from a rendered page, and Table 1 and the ablation of beta from the PDF text. In Table 5 the column 0-50% is the more confident half, with 74.23%, and the other half gave 73.96%. The opening now states the two-decision reading before the algebra. Added the ablation of beta, which is the direct evidence for decoupling.

Sources opened: Zhao et al. (arXiv 2203.08679) pp. 3-5, Eqs. 1-7, Algorithm 1, Tables 1 and 5.

Figure: `weights.svg`, both coefficients of ordinary KL against p_t. Our own SVG, computed or drawn by `checks/decoupled.py --figures`. No third-party artwork, so no third-party licence applies.

Final edit: unslop and technical-writing passes done.

Checks: `checks/decoupled.py` verifies the identity, the three-class numbers and that alpha=1, beta=1-p_t recovers KL.

Figure audit (issue #5 pilot): `fig1-dkd.svg` is an original schematic in our notation replacing `fig1-dkd.webp` (Figure 1, Zhao et al., https://arxiv.org/abs/2203.08679, Licence: CC BY 4.0) so it matches the house style and pairs with `weights.svg`. No third-party artwork remains.

Strict review (issue #9, 2026-12-30): added an abstract, a core statement and a check section, and replaced loose titles with technical ones. Removed a repeated comparison. Status moved from done to reviewed, because the sign-off covered the old text.
