Drafted, not reviewed. The light style review (write brief, step 2) has not run, so there was no style diff to check. `checks/mle.py` passes. `npm run check` was not run, so MDX, KaTeX, links and layout are untested.

## Checked

- `checks/mle.py` computes the coin, Gaussian, information-table, Hardy-Weinberg, exponential, Hodges, Freedman-projection and coverage numbers and the exercise answers, and runs the PyTorch sample. The sandwich coverage for the exponential model is simulated (200,000 samples, tolerance 0.25 points). Efron's 0.899, 0.641 and 0.343 are reproduced as the ratio of asymptotic variances of a slope orthogonal to the mean difference.
- Read for correctness, not numerically: Theorems 1-4, Propositions 1-2, the convex and quadratic appendices. The quadratic-likelihood proof (moment generating function) is written here, not taken from Geyer.
- Reopened while finishing: Stigler (history pages), Freedman (curved logit example, IID and cluster remarks, Huber paraphrase), Buja et al. (table 1, pp. 4 and 10).

## Unverified

- Fisher 1922, Geyer, Duchi, Murphy, Bishop, Shalev-Shwartz and Ben-David, Hajek, Efron and Kunstner were not reopened. Their quotes, page numbers and claims come from the source pack.
- Huber (1967), White (1982), Hodges, Le Cam, Cramer, Wald, Doob and Hotelling are cited through the surveys named in the text.
- The uniform strong law and the convex convergence lemma are cited, not proved.
- "Natural gradient treats a reparametrised model consistently to first order" and the asymptotic variance of the Laplace median are standard facts with no source opened.
- No source on likelihood ratio tests was opened, so the SPINE appendix item is omitted.

## Figures

All are in `public/figures/mle/`. None has a confirmed open licence, so keep them to private review until checked.

| File | Source | Licence |
| --- | --- | --- |
| `bishop-likelihood-heights.webp` | Bishop (2006), figure 1.14 | (c) Springer, all rights reserved |
| `bishop-mixture-singularity.webp` | Bishop (2006), figure 9.7 | same |
| `fisher-equal-information.webp` | Fisher (1922), figure 1 | public domain in the US, protected in life-plus-70 countries until the end of 2032; JSTOR scan |
| `buja-regressor-distribution.webp` | Buja et al., figure 2 | arXiv non-exclusive distribution licence, which grants no reuse |
| `kunstner-empirical-fisher.webp` | Kunstner, Balles and Hennig, figure 1 | same |

`bishop-variance-bias.webp` is not used. The pack's caption describes samples of two points, but the file shows one point in each panel, so the extraction seems to have lost points. Re-extract before using it.
