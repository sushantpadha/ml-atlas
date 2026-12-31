# Figure audit (#5)

Audit of all shipped figure assets against [issue #5](https://github.com/sushantpadha/ml-atlas/issues/5) and [docs/style/figures.md](style/figures.md), generated on 2026-12-31 from `atlas/main` (`096dfaf`), counting both HTML `<a href=...>` and Markdown `[text](url)` links inside `<figcaption>`.

The five pilot entries owned by PR #35 (`atlas/pr-35`, `e6910f5`: `affinity/tinyclip-fig2.webp`, `block/encoder-2017.webp`, `clip/clip-fig1-training.webp`, `decoupled/fig1-dkd.webp`, `linear/projection.webp`) are planned incoming `.webp` -> `.svg` replacements and are **not edited** here, keeping PR #36 independently applicable after PR #35.

## Summary

- `public/figures/`: **264** files (**222** `.webp` source figures, **42** `.svg` own-work diagrams) on `atlas/main` (`096dfaf`); **217** `.webp` and **47** `.svg` after PR #35 (`e6910f5`) replaces the five pilot `.webp` files with `.svg`
- `src/figures/`: **7** interactive TSX components (all own-work, all imported)
- Other `public/` assets: `favicon.svg` (site icon) and `site.webmanifest` (not chapter figures)
- Unreferenced `.webp` files in `public/figures/`: **46** (not cited in any `book/chapters/*.mdx` or `src/` file)
- Referenced figures missing `alt` text: **0**
- Referenced `.webp` figures missing caption link (`<a href=...>` or Markdown `[text](url)`) in `<figcaption>`: **13** (corrected from 78, which missed Markdown links)
- `.webp` files over 300 KB: **0**

## Inventory by part

| Part | Folders | `.webp` | `.svg` | Unreferenced `.webp` | Referenced `.webp` without caption link | Audit status |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Part 0 | 11 | 48 | 0 | 8 | 10 | Reviewed below (non-pilot) |
| Part 1 | 6 | 32 | 0 | 7 | 1 | Reviewed below (non-pilot; 31 `.webp`, 1 `.svg` after PR #35) |
| Part 2 | 5 | 19 | 0 | 5 | 1 | Queued |
| Part 3 | 5 | 28 | 0 | 6 | 0 | Queued (27 `.webp`, 1 `.svg` after PR #35) |
| Part 4 | 14 | 33 | 13 | 3 | 0 | Queued (32 `.webp`, 14 `.svg` after PR #35) |
| Part 5 | 27 | 48 | 22 | 16 | 0 | Queued (46 `.webp`, 24 `.svg` after PR #35) |
| Part 6 | 5 | 7 | 0 | 0 | 1 | Queued |
| Part 7 | 2 | 5 | 0 | 1 | 0 | Queued |
| Part 8 | 7 | 2 | 7 | 0 | 0 | Queued |

## Interactive figures (`src/figures/`)

| Component | Chapter | Provenance |
| --- | --- | --- |
| `src/figures/Axes.tsx` | `shapes` | Own work (computed/interactive) |
| `src/figures/Contours.tsx` | `gradients` | Own work (computed/interactive) |
| `src/figures/Pairs.tsx` | `tour` | Own work (computed/interactive) |
| `src/figures/Product.tsx` | `matmul` | Own work (computed/interactive) |
| `src/figures/Projection.tsx` | `dot` | Own work (computed/interactive) |
| `src/figures/Spread.tsx` | `scaling` | Own work (computed/interactive) |
| `src/figures/Tiles.tsx` | `online-softmax` | Own work (computed/interactive) |

## Unreferenced `.webp` assets in `public/figures/`

These files are not referenced in any `book/chapters/*.mdx` or `src/` file and are candidates for removal once confirmed unused:

- `affinity/clipkd-fig1ab.webp` (Part 5, 119.4 KB)
- `affinity/mobileclip-fig3.webp` (Part 5, 53.2 KB)
- `affinity/tinyclip-fig6.webp` (Part 5, 24.6 KB)
- `affinity/tinyclip-inheritance.webp` (Part 5, 37.6 KB)
- `affinity/tinyclip-temperature.webp` (Part 5, 11.5 KB)
- `batchnorm/batch-size.webp` (Part 2, 40.7 KB)
- `batchnorm/landscape.webp` (Part 2, 70.6 KB)
- `batchnorm/mnist-percentiles.webp` (Part 2, 24.0 KB)
- `batchnorm/noisy-bn.webp` (Part 2, 95.6 KB)
- `batchnorm/norm-equilibrium.webp` (Part 2, 53.6 KB)
- `entropy/mackay-surprisal-entropy.webp` (Part 0, 19.3 KB)
- `entropy/shannon51-english-bounds.webp` (Part 0, 58.6 KB)
- `factorisation/denton14-fig1-decomposition.webp` (Part 5, 21.4 KB)
- `factorisation/lora-fig1-reparametrisation.webp` (Part 5, 13.1 KB)
- `factorisation/svd-llm-fig2-whitening.webp` (Part 5, 26.8 KB)
- `factorisation/svd-llm-fig3-throughput.webp` (Part 5, 44.5 KB)
- `generalisation/network-variance.webp` (Part 1, 37.7 KB)
- `gradients/checkpoint-memory.webp` (Part 0, 44.1 KB)
- `gradients/cliff.webp` (Part 0, 30.9 KB)
- `gradients/forward-gradient.webp` (Part 0, 30.2 KB)
- `gradients/gradient-cost.webp` (Part 0, 31.0 KB)
- `gradients/steepest-norms.webp` (Part 0, 9.6 KB)
- `infonce/adversarial.webp` (Part 4, 15.0 KB)
- `kernels/ntk-embeddings.webp` (Part 1, 13.4 KB)
- `linear/collinearity-valley.webp` (Part 1, 22.7 KB)
- `linear/double-descent.webp` (Part 1, 40.1 KB)
- `linear/galton-regression.webp` (Part 1, 79.8 KB)
- `linear/leverage.webp` (Part 1, 33.6 KB)
- `linear/wrong-model.webp` (Part 1, 18.1 KB)
- `masked-image/mae-vs-supervised.webp` (Part 4, 21.0 KB)
- `masked-image/simmim-masking-variants.webp` (Part 4, 60.0 KB)
- `mle/bishop-variance-bias.webp` (Part 0, 21.7 KB)
- `positions/alibi-bias.webp` (Part 3, 8.0 KB)
- `positions/alibi-extrapolation.webp` (Part 3, 53.0 KB)
- `positions/interpolation.webp` (Part 3, 64.3 KB)
- `positions/nope-probe.webp` (Part 3, 36.0 KB)
- `positions/rope-bound.webp` (Part 3, 16.8 KB)
- `positions/tasks.webp` (Part 3, 69.8 KB)
- `rag/liu23-fig5-20-docs-position.webp` (Part 7, 35.5 KB)
- `soft-labels/bucila-compression.webp` (Part 5, 22.7 KB)
- `soft-labels/dkd-decomposition.webp` (Part 5, 45.8 KB)
- `soft-labels/muller-clusters.webp` (Part 5, 28.8 KB)
- `soft-labels/muller-distillation.webp` (Part 5, 23.0 KB)
- `soft-labels/stanton-fidelity.webp` (Part 5, 38.2 KB)
- `structured/hard-concrete.webp` (Part 5, 27.2 KB)
- `structured/lottery-reinit.webp` (Part 5, 43.9 KB)

## Detailed review: Parts 0 and 1

All `.webp` files in Parts 0 and 1 are cropped source figures without a recorded reuse licence in `book/reviews/<id>.md`. Per issue #5, each referenced figure is **unresolved** (replace with original work or verify explicit reuse permission) and each unreferenced figure should be removed.

### Part 0

| Chapter | File | Size | In chapter | Caption link | Status |
| --- | --- | ---: | --- | --- | --- |
| `adam` | `adam/adam-vs-amsgrad.webp` | 25.7 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `adam` | `adam/adaptive-generalisation.webp` | 63.7 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `adam` | `adam/decay-grid.webp` | 32.8 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `adam` | `adam/rare-classes.webp` | 33.4 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `adam` | `adam/tuning-ranking.webp` | 35.3 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `adam` | `adam/warmup-gpt2.webp` | 34.4 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `cross-entropy` | `cross-entropy/deletang-arithmetic-coding.webp` | 45.9 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `cross-entropy` | `cross-entropy/deletang-model-size.webp` | 24.5 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `cross-entropy` | `cross-entropy/gneiting-brier-log.webp` | 46.3 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `cross-entropy` | `cross-entropy/hui-belkin-librispeech.webp` | 15.9 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `cross-entropy` | `cross-entropy/shannon-binary-entropy.webp` | 20.3 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `entropy` | `entropy/mackay-surprisal-entropy.webp` | 19.3 KB | No | — | UNREFERENCED — remove |
| `entropy` | `entropy/paninski-plugin-bias.webp` | 21.0 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `entropy` | `entropy/shannon-binary-entropy.webp` | 16.2 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `entropy` | `entropy/shannon-grouping.webp` | 7.9 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `entropy` | `entropy/shannon51-english-bounds.webp` | 58.6 KB | No | — | UNREFERENCED — remove |
| `expectation` | `expectation/grouping.webp` | 7.7 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `expectation` | `expectation/jensen.webp` | 4.4 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `expectation` | `expectation/linearity-table.webp` | 7.5 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `expectation` | `expectation/tinyclip-batch.webp` | 12.7 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `gradients` | `gradients/checkpoint-memory.webp` | 44.1 KB | No | — | UNREFERENCED — remove |
| `gradients` | `gradients/cliff.webp` | 30.9 KB | No | — | UNREFERENCED — remove |
| `gradients` | `gradients/finite-difference.webp` | 30.4 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `gradients` | `gradients/forward-gradient.webp` | 30.2 KB | No | — | UNREFERENCED — remove |
| `gradients` | `gradients/gradient-cost.webp` | 31.0 KB | No | — | UNREFERENCED — remove |
| `gradients` | `gradients/steepest-norms.webp` | 9.6 KB | No | — | UNREFERENCED — remove |
| `mle` | `mle/bishop-likelihood-heights.webp` | 12.8 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `mle` | `mle/bishop-mixture-singularity.webp` | 14.6 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `mle` | `mle/bishop-variance-bias.webp` | 21.7 KB | No | — | UNREFERENCED — remove |
| `mle` | `mle/buja-regressor-distribution.webp` | 25.0 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `mle` | `mle/fisher-equal-information.webp` | 11.2 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `mle` | `mle/kunstner-empirical-fisher.webp` | 112.5 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `monte-carlo` | `monte-carlo/rare-loss.webp` | 22.1 KB | Yes | No (fix) | UNRESOLVED — verify licence or replace |
| `monte-carlo` | `monte-carlo/row-coverage.webp` | 39.4 KB | Yes | No (fix) | UNRESOLVED — verify licence or replace |
| `random-variables` | `random-variables/grinstead-square-uniform.webp` | 10.5 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `random-variables` | `random-variables/relu-pushforward.webp` | 25.5 KB | Yes | No (fix) | UNRESOLVED — verify licence or replace |
| `sampling` | `sampling/batch-laws.webp` | 50.9 KB | Yes | No (fix) | UNRESOLVED — verify licence or replace |
| `sampling` | `sampling/inverse-cdf.webp` | 11.5 KB | Yes | No (fix) | UNRESOLVED — verify licence or replace |
| `sgd` | `sgd/error-vs-batch.webp` | 20.3 KB | Yes | No (fix) | UNRESOLVED — verify licence or replace |
| `sgd` | `sgd/halving-steps.webp` | 48.1 KB | Yes | No (fix) | UNRESOLVED — verify licence or replace |
| `sgd` | `sgd/heavy-ball-cycle.webp` | 22.2 KB | Yes | No (fix) | UNRESOLVED — verify licence or replace |
| `sgd` | `sgd/optimal-rate-vs-batch.webp` | 20.4 KB | Yes | No (fix) | UNRESOLVED — verify licence or replace |
| `sgd` | `sgd/sg-vs-lbfgs.webp` | 37.3 KB | Yes | No (fix) | UNRESOLVED — verify licence or replace |
| `sgd` | `sgd/steps-vs-batch.webp` | 136.0 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `variance` | `variance/blitzstein-correlation.webp` | 28.2 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `variance` | `variance/blitzstein-within-between.webp` | 10.3 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `variance` | `variance/bouthillier-standard-error.webp` | 22.4 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `variance` | `variance/grinstead-die-averages.webp` | 7.2 KB | Yes | Yes | UNRESOLVED — verify licence or replace |

### Part 1

| Chapter | File | Size | In chapter | Caption link | Status |
| --- | --- | ---: | --- | --- | --- |
| `generalisation` | `generalisation/bias-variance.webp` | 25.1 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `generalisation` | `generalisation/double-descent.webp` | 32.2 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `generalisation` | `generalisation/holdout-reuse.webp` | 54.6 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `generalisation` | `generalisation/network-variance.webp` | 37.7 KB | No | — | UNREFERENCED — remove |
| `generalisation` | `generalisation/new-test-sets.webp` | 39.7 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `generalisation` | `generalisation/random-labels.webp` | 66.7 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `kernels` | `kernels/kernel-pca.webp` | 52.9 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `kernels` | `kernels/lazy-scale.webp` | 9.8 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `kernels` | `kernels/noise-kernel-network.webp` | 21.8 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `kernels` | `kernels/ntk-embeddings.webp` | 13.4 KB | No | — | UNREFERENCED — remove |
| `kernels` | `kernels/ntk-functions.webp` | 25.4 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `kernels` | `kernels/random-fourier.webp` | 4.5 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `linear` | `linear/collinearity-valley.webp` | 22.7 KB | No | — | UNREFERENCED — remove |
| `linear` | `linear/double-descent.webp` | 40.1 KB | No | — | UNREFERENCED — remove |
| `linear` | `linear/galton-regression.webp` | 79.8 KB | No | — | UNREFERENCED — remove |
| `linear` | `linear/leverage.webp` | 33.6 KB | No | — | UNREFERENCED — remove |
| `linear` | `linear/projection.webp` | 17.6 KB | Yes | Yes | PILOT (PR #35 `e6910f5` -> `linear/projection.svg`, do not edit) |
| `linear` | `linear/wrong-model.webp` | 18.1 KB | No | — | UNREFERENCED — remove |
| `logistic` | `logistic/bishop-gaussians.webp` | 24.5 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `logistic` | `logistic/calibration-shapes.webp` | 19.3 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `logistic` | `logistic/guo-reliability.webp` | 50.4 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `logistic` | `logistic/mle-phase.webp` | 9.5 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `logistic` | `logistic/ng-jordan.webp` | 17.6 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `logistic` | `logistic/sur-candes-bias.webp` | 85.1 KB | Yes | No (fix) | UNRESOLVED — verify licence or replace |
| `softmax` | `softmax/label-smoothing.webp` | 47.7 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `softmax` | `softmax/neural-collapse.webp` | 28.7 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `softmax` | `softmax/relu-regions.webp` | 8.5 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `softmax` | `softmax/sampled-softmax-bias.webp` | 37.6 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `softmax` | `softmax/unargmaxable.webp` | 20.4 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `svm` | `svm/errors.webp` | 16.3 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `svm` | `svm/margin.webp` | 23.2 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `svm` | `svm/quadratic.webp` | 177.8 KB | Yes | Yes | UNRESOLVED — verify licence or replace |

## Rollout queue (remaining parts)

Following issue #5's rollout order:
1. Parts 2 and 3 (47 `.webp` files across 10 folders)
2. Part 4, including `dino`, `deit` and `mobileclip` (33 `.webp`, 13 `.svg`)
3. Parts 5 and 8 (50 `.webp`, 29 `.svg`; excluding pilot entries in PR #35)
4. Part 6 (7 `.webp` across 5 folders)
5. Part 7 (5 `.webp` across 2 folders)
