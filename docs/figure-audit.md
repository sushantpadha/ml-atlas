# Figure audit (#5)

Audit of all shipped figure assets against [issue #5](https://github.com/sushantpadha/ml-atlas/issues/5) and [docs/style/figures.md](style/figures.md), extended through Parts 2–8 (including Part 7) on 2026-12-31 from `atlas/main` (`7d3f0ec`), counting both HTML `<a href=...>` and Markdown `[text](url)` links inside `<figcaption>`.

All five pilot replacements from PR #35 (`134b725`) are now merged into `atlas/main` as `.svg` own-work diagrams:
- `affinity/tinyclip-fig2.svg` (Part 5, replaces `.webp`)
- `block/encoder-2017.svg` (Part 3, replaces `.webp`)
- `clip/clip-fig1-training.svg` (Part 4, replaces `.webp`)
- `decoupled/fig1-dkd.svg` (Part 5, replaces `.webp`)
- `linear/projection.svg` (Part 1, replaces `.webp`)

The Parts 0–1 detailed review section below is left untouched for the other worker.

## Summary

- `public/figures/`: **264** files (**217** `.webp` source figures, **47** `.svg` own-work diagrams) on `atlas/main` (`7d3f0ec`)
- `src/figures/`: **7** interactive TSX components (all own-work, all imported)
- Other `public/` assets: `favicon.svg` (site icon) and `site.webmanifest` (not chapter figures)
- Unreferenced `.webp` files in `public/figures/`: **46** (not cited in any `book/chapters/*.mdx` or `src/` file)
- Referenced figures missing `alt` text: **0**
- Referenced `.webp` figures missing caption link (`<a href=...>` or Markdown `[text](url)`) in `<figcaption>`: **13**
- `.webp` files over 300 KB: **0**
- Parts 2–8 (including Part 7) permissions status:
  - **PERMITTED** (explicit CC BY 4.0 cited in caption): **3**
  - **OWN WORK** (`.svg`, incl. 4 merged pilots in Parts 3–5): **46**
  - **UNRESOLVED** (verify licence or replace; includes 1 CC BY-NC-SA 4.0): **104**
  - **UNREFERENCED** (`.webp` candidates for removal): **31**

## Inventory by part

| Part | Folders | `.webp` | `.svg` | Unreferenced `.webp` | Referenced `.webp` without caption link | Audit status |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Part 0 | 11 | 48 | 0 | 8 | 10 | Reviewed below (other worker) |
| Part 1 | 6 | 31 | 1 | 7 | 1 | Reviewed below (other worker; `linear/projection.svg` merged in PR #35) |
| Part 2 | 5 | 19 | 0 | 5 | 1 | Reviewed below (14 unresolved, 5 unref) |
| Part 3 | 5 | 27 | 1 | 6 | 0 | Reviewed below (3 CC BY 4.0, 18 unresolved, 6 unref, 1 SVG pilot) |
| Part 4 | 14 | 32 | 14 | 3 | 0 | Reviewed below (29 unresolved, 3 unref, 14 SVG incl. 1 pilot) |
| Part 5 | 27 | 46 | 24 | 16 | 0 | Reviewed below (30 unresolved, 16 unref, 24 SVG incl. 2 pilots) |
| Part 6 | 5 | 7 | 0 | 0 | 1 | Reviewed below (7 unresolved) |
| Part 7 | 2 | 5 | 0 | 1 | 0 | Reviewed below (4 unresolved, 1 unref) |
| Part 8 | 7 | 2 | 7 | 0 | 0 | Reviewed below (2 unresolved, 7 SVG) |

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

## Detailed review: Parts 2–8 (including Part 7)

All `.webp` files in Parts 2–8 were checked against `book/chapters/*.mdx` and `src/`. Three ACL Anthology figures in `gpt` explicitly cite CC BY 4.0 in their `<figcaption>` and are marked **PERMITTED**. One figure in `soft-labels` (`soft-labels/menon-teacher-depth.webp`) cites CC BY-NC-SA 4.0 and is marked **UNRESOLVED** for permissive reuse. All remaining referenced `.webp` figures lack an explicit permissive reuse licence record and are marked **UNRESOLVED — verify licence or replace**. All `.svg` files are own-work diagrams (including the 4 merged pilots in Parts 3–5 from PR #35 `134b725`).

### Part 2

| Chapter | File | Type | Size | In chapter | Caption link | Status |
| --- | --- | --- | ---: | --- | --- | --- |
| `backprop` | `backprop/baydin-graph.webp` | `.webp` | 8.0 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `backprop` | `backprop/baydin-time.webp` | `.webp` | 25.3 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `backprop` | `backprop/chen-memory.webp` | `.webp` | 18.5 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `backprop` | `backprop/rhw-symmetry.webp` | `.webp` | 20.0 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `backprop` | `backprop/werbos-table.webp` | `.webp` | 71.9 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `batchnorm` | `batchnorm/axes.webp` | `.webp` | 76.7 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `batchnorm` | `batchnorm/batch-size.webp` | `.webp` | 40.7 KB | No | — | UNREFERENCED — remove |
| `batchnorm` | `batchnorm/landscape.webp` | `.webp` | 70.6 KB | No | — | UNREFERENCED — remove |
| `batchnorm` | `batchnorm/mnist-percentiles.webp` | `.webp` | 24.0 KB | No | — | UNREFERENCED — remove |
| `batchnorm` | `batchnorm/noisy-bn.webp` | `.webp` | 95.6 KB | No | — | UNREFERENCED — remove |
| `batchnorm` | `batchnorm/norm-equilibrium.webp` | `.webp` | 53.6 KB | No | — | UNREFERENCED — remove |
| `initialisation` | `initialisation/degradation.webp` | `.webp` | 61.2 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `initialisation` | `initialisation/glorot-gradients.webp` | `.webp` | 56.5 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `initialisation` | `initialisation/he-depth.webp` | `.webp` | 47.0 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `initialisation` | `initialisation/isometry-training.webp` | `.webp` | 69.0 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `initialisation` | `initialisation/trainable-depth.webp` | `.webp` | 47.9 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `initialisation` | `initialisation/width-depth.webp` | `.webp` | 38.5 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `layernorm` | `layernorm/token-lines.webp` | `.webp` | 23.0 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `mlp` | `mlp/xor-features.webp` | `.webp` | 15.2 KB | Yes | No (fix) | UNRESOLVED — add caption link; verify licence or replace |

### Part 3

| Chapter | File | Type | Size | In chapter | Caption link | Status |
| --- | --- | --- | ---: | --- | --- | --- |
| `attention` | `attention/alignment.webp` | `.webp` | 13.2 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `attention` | `attention/dispersion.webp` | `.webp` | 16.8 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `attention` | `attention/head.webp` | `.webp` | 6.5 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `attention` | `attention/length.webp` | `.webp` | 24.5 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `block` | `block/dong-residual.webp` | `.webp` | 54.6 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `block` | `block/encoder-2017.svg` | `.svg` | 3.0 KB | Yes | Yes | OWN WORK — merged pilot replacement (PR #35 `134b725`) |
| `block` | `block/geva-memory.webp` | `.webp` | 25.6 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `block` | `block/michel-pruning.webp` | `.webp` | 31.5 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `block` | `block/prenorm-gradients.webp` | `.webp` | 51.2 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `block` | `block/prenorm-layers.webp` | `.webp` | 13.8 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `gpt` | `gpt/beam-probability.webp` | `.webp` | 22.5 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `gpt` | `gpt/empty-translation.webp` | `.webp` | 14.6 KB | Yes | Yes | PERMITTED — CC BY 4.0 cited in caption |
| `gpt` | `gpt/masked-vs-causal.webp` | `.webp` | 17.8 KB | Yes | Yes | PERMITTED — CC BY 4.0 cited in caption |
| `gpt` | `gpt/neural-lm.webp` | `.webp` | 27.1 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `gpt` | `gpt/shot-settings.webp` | `.webp` | 34.4 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `gpt` | `gpt/termination.webp` | `.webp` | 26.1 KB | Yes | Yes | PERMITTED — CC BY 4.0 cited in caption |
| `positions` | `positions/alibi-bias.webp` | `.webp` | 8.0 KB | No | — | UNREFERENCED — remove |
| `positions` | `positions/alibi-extrapolation.webp` | `.webp` | 53.0 KB | No | — | UNREFERENCED — remove |
| `positions` | `positions/interpolation.webp` | `.webp` | 64.3 KB | No | — | UNREFERENCED — remove |
| `positions` | `positions/nope-probe.webp` | `.webp` | 36.0 KB | No | — | UNREFERENCED — remove |
| `positions` | `positions/rope-bound.webp` | `.webp` | 16.8 KB | No | — | UNREFERENCED — remove |
| `positions` | `positions/tasks.webp` | `.webp` | 69.8 KB | No | — | UNREFERENCED — remove |
| `vit` | `vit/augreg.webp` | `.webp` | 29.9 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `vit` | `vit/data-size.webp` | `.webp` | 48.8 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `vit` | `vit/learned-heads.webp` | `.webp` | 29.8 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `vit` | `vit/position-similarity.webp` | `.webp` | 15.2 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `vit` | `vit/shifted-windows.webp` | `.webp` | 23.4 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `vit` | `vit/vit-model.webp` | `.webp` | 37.5 KB | Yes | Yes | UNRESOLVED — verify licence or replace |

### Part 4

| Chapter | File | Type | Size | In chapter | Caption link | Status |
| --- | --- | --- | ---: | --- | --- | --- |
| `clip` | `clip/cherti-fig1-compute.webp` | `.webp` | 18.1 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `clip` | `clip/clip-fig1-training.svg` | `.svg` | 4.9 KB | Yes | Yes | OWN WORK — merged pilot replacement (PR #35 `134b725`) |
| `clip` | `clip/clip-fig13-shift.webp` | `.webp` | 33.9 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `clip` | `clip/clip-fig2-efficiency.webp` | `.webp` | 34.2 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `clip` | `clip/fang-fig1-robustness.webp` | `.webp` | 48.9 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `clip` | `clip/grid.svg` | `.svg` | 2.4 KB | Yes | No | OWN WORK — SVG diagram |
| `clip` | `clip/udandarao-fig2-frequency.webp` | `.webp` | 39.6 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `dino` | `dino/edges.svg` | `.svg` | 2.1 KB | Yes | Yes | OWN WORK — SVG diagram |
| `dino` | `dino/fig1-attention.webp` | `.webp` | 131.5 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `dino` | `dino/fig2-self-distillation.webp` | `.webp` | 18.1 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `infonce` | `infonce/adversarial.webp` | `.webp` | 15.0 KB | No | — | UNREFERENCED — remove |
| `infonce` | `infonce/bias-batch.webp` | `.webp` | 91.2 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `infonce` | `infonce/horizon.webp` | `.webp` | 13.4 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `infonce` | `infonce/invertible.webp` | `.webp` | 15.8 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `infonce` | `infonce/moco-negatives.webp` | `.webp` | 29.8 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `infonce` | `infonce/posterior.svg` | `.svg` | 1.4 KB | Yes | No | OWN WORK — SVG diagram |
| `infonce` | `infonce/prediction.webp` | `.webp` | 39.0 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `masked-image` | `masked-image/mae-architecture.webp` | `.webp` | 18.6 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `masked-image` | `masked-image/mae-mask-ratio.webp` | `.webp` | 25.9 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `masked-image` | `masked-image/mae-reconstruction.webp` | `.webp` | 39.6 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `masked-image` | `masked-image/mae-vs-supervised.webp` | `.webp` | 21.0 KB | No | — | UNREFERENCED — remove |
| `masked-image` | `masked-image/simmim-masking-variants.webp` | `.webp` | 60.0 KB | No | — | UNREFERENCED — remove |
| `metrics` | `metrics/gallery.svg` | `.svg` | 1.7 KB | Yes | No | OWN WORK — SVG diagram |
| `metrics` | `metrics/scan-fig5-captions.webp` | `.webp` | 37.8 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `moco` | `moco/moco-fig1-dictionary.webp` | `.webp` | 11.0 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `moco` | `moco/moco-fig2-mechanisms.webp` | `.webp` | 15.9 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `moco` | `moco/queue.svg` | `.svg` | 4.5 KB | Yes | Yes | OWN WORK — SVG diagram |
| `noise` | `noise/debiased-fig1.webp` | `.webp` | 31.6 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `noise` | `noise/gradients.svg` | `.svg` | 1.9 KB | Yes | No | OWN WORK — SVG diagram |
| `representation` | `representation/pairing.svg` | `.svg` | 1.1 KB | Yes | No | OWN WORK — SVG diagram |
| `representation` | `representation/simclr-fig8-heads.webp` | `.webp` | 15.7 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `siglip` | `siglip/chunks.svg` | `.svg` | 3.7 KB | Yes | No | OWN WORK — SVG diagram |
| `siglip` | `siglip/siglip-fig1.webp` | `.webp` | 37.2 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `siglip` | `siglip/siglip-fig2-batch.webp` | `.webp` | 20.2 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `simclr` | `simclr/mask.svg` | `.svg` | 5.7 KB | Yes | Yes | OWN WORK — SVG diagram |
| `simclr` | `simclr/simclr-fig2-framework.webp` | `.webp` | 14.1 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `simclr` | `simclr/simclr-fig4-augmentations.webp` | `.webp` | 82.0 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `simclr` | `simclr/simclr-fig6-histograms.webp` | `.webp` | 18.1 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `temperature` | `temperature/gradient-norm.svg` | `.svg` | 5.7 KB | Yes | No | OWN WORK — SVG diagram |
| `temperature` | `temperature/ratio.webp` | `.webp` | 17.2 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `triplet` | `triplet/facenet-fig3.webp` | `.webp` | 13.0 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `triplet` | `triplet/hinge.svg` | `.svg` | 1.2 KB | Yes | No | OWN WORK — SVG diagram |
| `vlm` | `vlm/llava-fig1.webp` | `.webp` | 30.6 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `vlm` | `vlm/masks.svg` | `.svg` | 4.6 KB | Yes | No | OWN WORK — SVG diagram |
| `zero-shot` | `zero-shot/clip-fig1-zero-shot.webp` | `.webp` | 25.1 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `zero-shot` | `zero-shot/prompt-mean.svg` | `.svg` | 1.9 KB | Yes | No | OWN WORK — SVG diagram |

### Part 5

| Chapter | File | Type | Size | In chapter | Caption link | Status |
| --- | --- | --- | ---: | --- | --- | --- |
| `affinity` | `affinity/clipkd-fig1ab.webp` | `.webp` | 119.4 KB | No | — | UNREFERENCED — remove |
| `affinity` | `affinity/mobileclip-fig3.webp` | `.webp` | 53.2 KB | No | — | UNREFERENCED — remove |
| `affinity` | `affinity/tinyclip-fig2.svg` | `.svg` | 5.6 KB | Yes | Yes | OWN WORK — merged pilot replacement (PR #35 `134b725`) |
| `affinity` | `affinity/tinyclip-fig6.webp` | `.webp` | 24.6 KB | No | — | UNREFERENCED — remove |
| `affinity` | `affinity/tinyclip-inheritance.webp` | `.webp` | 37.6 KB | No | — | UNREFERENCED — remove |
| `affinity` | `affinity/tinyclip-temperature.webp` | `.webp` | 11.5 KB | No | — | UNREFERENCED — remove |
| `affinity` | `affinity/two-softmaxes.svg` | `.svg` | 9.8 KB | Yes | Yes | OWN WORK — SVG diagram |
| `clip-kd` | `clip-kd/crd-fd.webp` | `.webp` | 119.4 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `clip-kd` | `clip-kd/scores-and-design.svg` | `.svg` | 3.2 KB | Yes | Yes | OWN WORK — SVG diagram |
| `crd` | `crd/fig1a-compression.webp` | `.webp` | 26.7 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `crd` | `crd/posterior.svg` | `.svg` | 4.5 KB | Yes | Yes | OWN WORK — SVG diagram |
| `decoupled` | `decoupled/fig1-dkd.svg` | `.svg` | 3.2 KB | Yes | Yes | OWN WORK — merged pilot replacement (PR #35 `134b725`) |
| `decoupled` | `decoupled/weights.svg` | `.svg` | 1.4 KB | Yes | Yes | OWN WORK — SVG diagram |
| `deit` | `deit/fig2-token.webp` | `.webp` | 26.6 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `factorisation` | `factorisation/denton14-fig1-decomposition.webp` | `.webp` | 21.4 KB | No | — | UNREFERENCED — remove |
| `factorisation` | `factorisation/denton14-fig3-speedup-loss.webp` | `.webp` | 30.6 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `factorisation` | `factorisation/lora-fig1-reparametrisation.webp` | `.webp` | 13.1 KB | No | — | UNREFERENCED — remove |
| `factorisation` | `factorisation/svd-llm-fig2-whitening.webp` | `.webp` | 26.8 KB | No | — | UNREFERENCED — remove |
| `factorisation` | `factorisation/svd-llm-fig3-throughput.webp` | `.webp` | 44.5 KB | No | — | UNREFERENCED — remove |
| `families` | `families/rotated-triangle.svg` | `.svg` | 1.5 KB | Yes | No | OWN WORK — SVG diagram |
| `families` | `families/survey-fig3.webp` | `.webp` | 87.4 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `fitnets` | `fitnets/fig1-stages.webp` | `.webp` | 61.2 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `formats` | `formats/grid-at-one.svg` | `.svg` | 1.2 KB | Yes | No | OWN WORK — SVG diagram |
| `formats` | `formats/mixed.webp` | `.webp` | 37.9 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `inheritance` | `inheritance/slices.svg` | `.svg` | 5.8 KB | Yes | Yes | OWN WORK — SVG diagram |
| `inheritance` | `inheritance/tinyclip-fig3.webp` | `.webp` | 37.8 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `inheritance` | `inheritance/tinyclip-fig4.webp` | `.webp` | 22.8 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `learned-masks` | `learned-masks/gate.svg` | `.svg` | 8.0 KB | Yes | No | OWN WORK — SVG diagram |
| `learned-masks` | `learned-masks/hard-concrete.webp` | `.webp` | 34.5 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `lottery` | `lottery/fork.svg` | `.svg` | 1.7 KB | Yes | Yes | OWN WORK — SVG diagram |
| `lottery` | `lottery/tickets.webp` | `.webp` | 99.6 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `magnitude` | `magnitude/paths.svg` | `.svg` | 7.7 KB | Yes | No | OWN WORK — SVG diagram |
| `magnitude` | `magnitude/synapses.webp` | `.webp` | 39.6 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `magnitude` | `magnitude/weights.webp` | `.webp` | 24.9 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `mobileclip` | `mobileclip/reinforced.webp` | `.webp` | 53.2 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `mobileclip` | `mobileclip/two-batches.svg` | `.svg` | 3.1 KB | Yes | Yes | OWN WORK — SVG diagram |
| `on-policy` | `on-policy/minillm-fig3.webp` | `.webp` | 29.3 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `on-policy` | `on-policy/visited.svg` | `.svg` | 1.5 KB | Yes | Yes | OWN WORK — SVG diagram |
| `patient` | `patient/fig2-designs.webp` | `.webp` | 133.1 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `ptq` | `ptq/clip-sweep.svg` | `.svg` | 25.6 KB | Yes | No | OWN WORK — SVG diagram |
| `ptq` | `ptq/grids.webp` | `.webp` | 30.7 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `qat` | `qat/simulated.webp` | `.webp` | 51.8 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `qat` | `qat/staircase.svg` | `.svg` | 2.7 KB | Yes | No | OWN WORK — SVG diagram |
| `qat` | `qat/ste.webp` | `.webp` | 27.1 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `redundancy` | `redundancy/macs.svg` | `.svg` | 3.1 KB | Yes | No | OWN WORK — SVG diagram |
| `relational` | `relational/fig1-relational.webp` | `.webp` | 49.1 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `relational` | `relational/triangles.svg` | `.svg` | 1.5 KB | Yes | Yes | OWN WORK — SVG diagram |
| `reverse-kl` | `reverse-kl/minillm-fig2.webp` | `.webp` | 28.3 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `sequence-kd` | `sequence-kd/fig1-levels.webp` | `.webp` | 48.8 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `sequence-kd` | `sequence-kd/tree.svg` | `.svg` | 1.2 KB | Yes | Yes | OWN WORK — SVG diagram |
| `soft-labels` | `soft-labels/bucila-compression.webp` | `.webp` | 22.7 KB | No | — | UNREFERENCED — remove |
| `soft-labels` | `soft-labels/dkd-decomposition.webp` | `.webp` | 45.8 KB | No | — | UNREFERENCED — remove |
| `soft-labels` | `soft-labels/menon-teacher-depth.webp` | `.webp` | 60.6 KB | Yes | Yes | UNRESOLVED (CC BY-NC-SA 4.0) — replace for permissive reuse |
| `soft-labels` | `soft-labels/muller-clusters.webp` | `.webp` | 28.8 KB | No | — | UNREFERENCED — remove |
| `soft-labels` | `soft-labels/muller-distillation.webp` | `.webp` | 23.0 KB | No | — | UNREFERENCED — remove |
| `soft-labels` | `soft-labels/stanton-fidelity.webp` | `.webp` | 38.2 KB | No | — | UNREFERENCED — remove |
| `soft-labels` | `soft-labels/wrong-classes.svg` | `.svg` | 2.6 KB | Yes | No | OWN WORK — SVG diagram |
| `stages` | `stages/schedule.svg` | `.svg` | 2.6 KB | Yes | Yes | OWN WORK — SVG diagram |
| `stages` | `stages/tinyclip-fig6.webp` | `.webp` | 24.6 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `structured` | `structured/cuts.svg` | `.svg` | 1.2 KB | Yes | No | OWN WORK — SVG diagram |
| `structured` | `structured/hard-concrete.webp` | `.webp` | 27.2 KB | No | — | UNREFERENCED — remove |
| `structured` | `structured/heads.webp` | `.webp` | 45.8 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `structured` | `structured/lottery-reinit.webp` | `.webp` | 43.9 KB | No | — | UNREFERENCED — remove |
| `structured` | `structured/obd-magnitude.webp` | `.webp` | 19.0 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `structured` | `structured/tinyclip-kept.webp` | `.webp` | 26.7 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `structured` | `structured/units-removed.webp` | `.webp` | 31.5 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `traces` | `traces/fig2-two-tasks.webp` | `.webp` | 36.2 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `traces` | `traces/graphs.svg` | `.svg` | 1.9 KB | Yes | Yes | OWN WORK — SVG diagram |
| `transfer` | `transfer/channel-swap.svg` | `.svg` | 4.9 KB | Yes | No | OWN WORK — SVG diagram |
| `transfer` | `transfer/fig1-attention.webp` | `.webp` | 51.8 KB | Yes | Yes | UNRESOLVED — verify licence or replace |

### Part 6

| Chapter | File | Type | Size | In chapter | Caption link | Status |
| --- | --- | --- | ---: | --- | --- | --- |
| `cpu-gpu` | `cpu-gpu/lee-kernel-ratios.webp` | `.webp` | 15.6 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `cpu-gpu` | `cpu-gpu/nvidia-transistor-budget.webp` | `.webp` | 19.0 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `flashattention` | `flashattention/tiling.webp` | `.webp` | 57.3 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `simt` | `simt/lindholm-warp-scheduling.webp` | `.webp` | 32.9 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `throughput` | `throughput/caqa-latency-lags-bandwidth.webp` | `.webp` | 35.7 KB | Yes | No (fix) | UNRESOLVED — add caption link; verify licence or replace |
| `warps` | `warps/volta-independent-scheduling.webp` | `.webp` | 54.2 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `warps` | `warps/volta-serialised-branches.webp` | `.webp` | 27.9 KB | Yes | Yes | UNRESOLVED — verify licence or replace |

### Part 7

| Chapter | File | Type | Size | In chapter | Caption link | Status |
| --- | --- | --- | ---: | --- | --- | --- |
| `lora` | `lora/parallel.webp` | `.webp` | 15.4 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `rag` | `rag/gao23-fig3-citation-recall-precision.webp` | `.webp` | 91.9 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `rag` | `rag/karpukhin20-fig1-topk-by-train-size.webp` | `.webp` | 42.0 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `rag` | `rag/lewis20-fig3-left-nq-em-by-k.webp` | `.webp` | 11.3 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `rag` | `rag/liu23-fig5-20-docs-position.webp` | `.webp` | 35.5 KB | No | — | UNREFERENCED — remove |

### Part 8

| Chapter | File | Type | Size | In chapter | Caption link | Status |
| --- | --- | --- | ---: | --- | --- | --- |
| `a0` | `a0/checkpoints.svg` | `.svg` | 1.3 KB | Yes | No | OWN WORK — SVG diagram |
| `a1` | `a1/audit.svg` | `.svg` | 1.8 KB | Yes | No | OWN WORK — SVG diagram |
| `data` | `data/relevance.svg` | `.svg` | 0.9 KB | Yes | No | OWN WORK — SVG diagram |
| `experiment` | `experiment/worksheet.svg` | `.svg` | 4.2 KB | Yes | No | OWN WORK — SVG diagram |
| `paper` | `paper/comparisons.svg` | `.svg` | 1.5 KB | Yes | Yes | OWN WORK — SVG diagram |
| `paper` | `paper/tinyclip-fig1.webp` | `.webp` | 30.0 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `paper` | `paper/tinyclip-supp-fig7.webp` | `.webp` | 18.4 KB | Yes | Yes | UNRESOLVED — verify licence or replace |
| `repository` | `repository/gather.svg` | `.svg` | 3.3 KB | Yes | No | OWN WORK — SVG diagram |
| `results` | `results/tradeoff.svg` | `.svg` | 0.7 KB | Yes | No | OWN WORK — SVG diagram |


## Rollout queue (next replacement batches)

Remaining unresolved referenced `.webp` figures in Parts 2–8 (**104** total; plus **31** unreferenced `.webp` removals):
1. **Batch A — Parts 2 & 3**: **32** unresolved referenced `.webp` (**14** Part 2, **18** Part 3; fix missing caption link on `mlp/xor-features.webp`), remove **11** unreferenced `.webp`. (`gpt` has 3 CC BY 4.0 figures already permitted; `block/encoder-2017.svg` merged in PR #35.)
2. **Batch B — Part 4**: **29** unresolved referenced `.webp`, remove **3** unreferenced `.webp`. (`clip/clip-fig1-training.svg` merged in PR #35.)
3. **Batch C — Parts 5 & 8**: **32** unresolved referenced `.webp` (**30** Part 5 incl. CC BY-NC-SA 4.0 `soft-labels/menon-teacher-depth.webp`, **2** Part 8), remove **16** unreferenced `.webp`. (`affinity/tinyclip-fig2.svg` and `decoupled/fig1-dkd.svg` merged in PR #35.)
4. **Batch D — Part 6**: **7** unresolved referenced `.webp` (fix missing caption link on `throughput/caqa-latency-lags-bandwidth.webp`).
5. **Batch E — Part 7**: **4** unresolved referenced `.webp`, remove **1** unreferenced `.webp` (`rag/liu23-fig5-20-docs-position.webp`).
