PASS: every remaining claim is supported by an opened source, derived in the chapter or computed in `checks/logistic.py`, apart from the minor items under Unverified. Tier full.

Checked: Bishop sections 4.2.1, 4.3.2 and 4.3.3; Cramer 2002; Candès and Sur 2018; Sur and Candès 2019; Guo et al. 2017; Niculescu-Mizil and Caruana 2005; Minderer et al. 2021; Bai et al. 2021; Efron 1975; Ng and Jordan 2001; King and Zeng 2001; Owen 2007; Minka 2003; ISLP section 4.3; the six figures against their captions. `python3 checks/logistic.py` passed.

Fixed: the bound on the log loss push holds for the score, not the weights (the old text said one odd evening cannot shake the fit); a base-rate gap is one possible cause of a mean prediction that is off.

Added claims: rewritten to full tier from the source pack, with theorem and proof, Newton, population fit and proper losses, decision rule with reject option, calibration, high-dimensional regime, coefficients and imbalance, generative and probit comparisons, two appendices. The reject rule, precision example and new questions are derived, with numbers in the check script.

Unverified: Albert and Anderson, Platt, Cover, Verhulst, Berkson and the other historical papers are cited through Candès and Sur, Niculescu-Mizil and Cramer. Buja et al. was checked only by search. The Sur and Candès and Bai theorems were read as statements, not proofs. Figure licences unchecked: fig. 4.10 of Bishop; fig. 6(a) and 3 of Sur and Candès; fig. 1 of Guo et al.; fig. 6 of Niculescu-Mizil and Caruana; fig. 1 of Ng and Jordan (source URLs are in the captions).

Not run: `npm run check` and the browser check (build excluded from this task).

Where to look: the `calibration`, `dimension` and `coefficients` sections; page layout of the six figures and two tables.

Strict review for issue #9 (2026-12-30): read in full. Rederived the theorem, the Newton form and the appendices. Three titles and the opening now name the technical content. Figures from Guo et al. and Sur and Candes are under the arXiv non-exclusive licence. The licences of the Bishop, Niculescu-Mizil and Caruana, and Ng and Jordan figures were not looked up.

Figure audit (#5, 2026-12-31): 6 referenced `.webp` figure(s) unresolved (licence unchecked; replace or verify permission); 1 missing caption link (`<a href=...>` or Markdown `[text](url)`) in `<figcaption>` (`sur-candes-bias.webp`). See `docs/figure-audit.md`.

- Figure provenance (#5): replaced `bishop-gaussians.webp`, `calibration-shapes.webp`, `guo-reliability.webp`, `mle-phase.webp`, `sur-candes-bias.webp`, and `ng-jordan.webp` with original schematic SVGs.
