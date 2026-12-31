PASS. Every remaining claim is supported or listed below as minor and unverified.

## Checked

- `checks/mle.py` passes, including the new lines for the three added claims.
- Reopened: Stigler (pp. 2-9, 13-18), Fisher 1922 (pp. 15-20), Freedman (pp. 1-6), Buja et al. (pp. 4-5, 9-10, 15-16), Duchi (pp. 379-383), Geyer (pp. 1-2, 20-23), Kunstner (pp. 1-9), Bishop (pp. 46-48, 454), Shalev-Shwartz and Ben-David (pp. 343-345), Murphy (pp. 188-189), Efron (pp. 2-4).

## Fixed

- The Hardy-Weinberg example of H = J under a wrong model was false: mean and variance fix a distribution on {0, 1, 2}. Replaced by a unit-variance non-Gaussian fitted with N(theta, 1).
- Kunstner's table 1 does not list observed information, and the Gauss-Newton proposition is Martens's (2014), not theirs.
- Page links: Bishop figure 1.14 is p. 46; Freedman's non-identical-responses remark is p. 4.
- Wrong-model history now includes Cox, Eicker and Berk. Doob's proof now carries its correction.
- Each observation displaces the estimate by H^-1 s / n, not H^-1 s.
- Smaller: the Ferguson attribution, the biased-estimator inference, bootstrap validity, the convex-family condition.

## Added claims

- Natural-gradient covariance under reparametrisation, derived in the text and checked numerically.
- n Var of the Laplace median tends to b^2, checked by exact quadrature.

## Unverified (minor)

- Hajek (1970) was not reopened (Springer asks for a login); the convolution theorem rests on the source pack.
- The uniform strong law and the convex convergence lemma are cited, not proved.
- Huber, White, Cox, Eicker, Berk, Le Cam, Neyman-Scott, Wald, Doob, Cramer, Hotelling and Martens are cited through the surveys named in the text.
- `npm run check` was not run, so MDX, KaTeX, links and layout are untested.

## Where to look

- Figure licences are unconfirmed (Bishop, Buja, Kunstner; Fisher outside the US), so keep them to private review.
- `public/figures/mle/bishop-variance-bias.webp` is unused and appears to have lost points in extraction.

Strict review for issue #9 (2026-12-30): read in full against STYLE.md. No claims changed.

Figure audit (#5, 2026-12-31): 5 referenced `.webp` figure(s) unresolved (licence unchecked; replace or verify permission); 1 unreferenced `.webp` file(s) in `public/figures/mle/` (`bishop-variance-bias.webp`). See `docs/figure-audit.md`.

Figure audit update (#5, Batch 2): replaced `mle/bishop-likelihood-heights.webp` with original scripted plot `bishop-likelihood-heights.svg` (`checks/figures_part0.py`, illustrative data points).

Figure audit update (#5, Batch 3): replaced `mle/fisher-equal-information.webp` (exact Cauchy(0,1) vs Normal(0,2) densities) and `mle/bishop-mixture-singularity.webp` (illustrative two-Gaussian mixture singularity) with original scripted SVGs (`checks/figures_part0.py`).

Figure audit update (#5, Batch 4): replaced `mle/buja-regressor-distribution.webp` (exact population OLS fits under two Gaussian input densities) and `mle/kunstner-empirical-fisher.webp` (synthetic linear least-squares GD/NGD/EF vector fields and paths) with original scripted SVGs (`checks/figures_part0_batch4.py`). Superseded `.webp` files removed.
