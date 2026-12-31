# Figure audit (#5)

Final reconciliation of shipped figure assets against [issue #5](https://github.com/sushantpadha/ml-atlas/issues/5) and [docs/style/figures.md](style/figures.md) on `atlas/main` (`558df6c`, after PR #52 merged).

Caption citations alone do not establish evergreen reuse rights; every retained third-party asset below is cross-checked against its primary-source record in `book/reviews/<chapter>.md` (where present).

## Summary

- `public/figures/`: **218** files (**199** `.svg` own-work diagrams, **19** `.webp` assets)
- `src/figures/`: **7** interactive TSX components (`Axes`, `Contours`, `Pairs`, `Product`, `Projection`, `Spread`, `Tiles`), all own-work
- Other `public/` assets: `atlas.svg`, `manifest.webmanifest` (not chapter figures)
- Unused files in `public/figures/`: **0** (all 46 previously unreferenced `.webp` files have been removed)
- Broken `figures/` references across `book/chapters/*.mdx` and `src/`: **0**
- Referenced figures missing `alt` text: **0**
- Referenced `.webp` figures missing `<figcaption>` or source link: **0**
- Referenced `.svg` figures missing `<figcaption>`: **0** (**32** own-work `.svg` diagrams have no external source link because they are original schematics/plots)
- Files over 300 KB: **0**

Breakdown of the **19** remaining `.webp` files on `atlas/main` (`558df6c`):
- **18** retained third-party `.webp` figures with primary-source CC BY 4.0 licence recorded in `book/reviews/<chapter>.md` and cited in `<figcaption>`
- **1** retained own-work `.webp` figure (`mlp/xor-features.webp`, generated from project script; weights from Goodfellow et al. 2016 §6.1)
- **0** unresolved figures on `atlas/main`

## Remaining `.webp` assets (19)

### Retained third-party assets (18 — CC BY 4.0 recorded in chapter review)

| Chapter | File | Size | Source & licence | Review record |
| --- | --- | ---: | --- | --- |
| `attention` | `attention/dispersion.webp` | 16.8 KB | arXiv:2410.01104 fig. 2, CC BY 4.0 | `book/reviews/attention.md` |
| `backprop` | `backprop/baydin-graph.webp` | 8.0 KB | arXiv:1502.05767 fig. 4, CC BY 4.0 | `book/reviews/backprop.md` |
| `backprop` | `backprop/baydin-time.webp` | 25.3 KB | arXiv:1502.05767 fig. 5, CC BY 4.0 | `book/reviews/backprop.md` |
| `zero-shot` | `clip/cherti-fig1-compute.webp` | 18.1 KB | arXiv:2212.07143 fig. 1a, CC BY 4.0 | `book/reviews/zero-shot.md` |
| `zero-shot` | `clip/udandarao-fig2-frequency.webp` | 39.6 KB | arXiv:2404.04125 fig. 2, CC BY 4.0 | `book/reviews/zero-shot.md` |
| `cross-entropy` | `cross-entropy/deletang-model-size.webp` | 24.5 KB | arXiv:2309.10668 fig. 2, CC BY 4.0 | `book/reviews/cross-entropy.md` |
| `dino` | `dino/fig1-attention.webp` | 131.5 KB | arXiv:2104.14294 fig. 1, CC BY 4.0 | `book/reviews/dino.md` |
| `dino` | `dino/fig2-self-distillation.webp` | 18.1 KB | arXiv:2104.14294 fig. 2, CC BY 4.0 | `book/reviews/dino.md` |
| `gpt` | `gpt/empty-translation.webp` | 14.6 KB | ACL D19-1331 fig. 3, CC BY 4.0 | `book/reviews/gpt.md` |
| `gpt` | `gpt/masked-vs-causal.webp` | 17.8 KB | ACL N19-1423 fig. 3, CC BY 4.0 | `book/reviews/gpt.md` |
| `gpt` | `gpt/termination.webp` | 26.1 KB | ACL 2023.acl-long.543 fig. 1, CC BY 4.0 | `book/reviews/gpt.md` |
| `masked-image` | `masked-image/mae-mask-ratio.webp` | 25.9 KB | arXiv:2111.06377 fig. 5, CC BY 4.0 | `book/reviews/masked-image.md` |
| `masked-image` | `masked-image/mae-reconstruction.webp` | 39.6 KB | arXiv:2111.06377 fig. 2, CC BY 4.0 | `book/reviews/masked-image.md` |
| `sgd` | `sgd/steps-vs-batch.webp` | 136.0 KB | JMLR v20/18-789 fig. 1, CC BY 4.0 | `book/reviews/sgd.md` |
| `siglip` | `siglip/siglip-fig1.webp` | 37.2 KB | arXiv:2303.15343 fig. 1(c), CC BY 4.0 | `book/reviews/siglip.md` |
| `siglip` | `siglip/siglip-fig2-batch.webp` | 20.2 KB | arXiv:2303.15343 fig. 2, CC BY 4.0 | `book/reviews/siglip.md` |
| `variance` | `variance/bouthillier-standard-error.webp` | 22.4 KB | arXiv:2103.03098 fig. 5, CC BY 4.0 | `book/reviews/variance.md` |
| `vlm` | `vlm/llava-fig1.webp` | 30.6 KB | arXiv:2304.08485 fig. 1, CC BY 4.0 | `book/reviews/vlm.md` |

### Retained own-work `.webp` (1)

| Chapter | File | Size | Evidence |
| --- | --- | ---: | --- |
| `mlp` | `mlp/xor-features.webp` | 15.2 KB | Generated from project script (`book/packs/mlp.md`); weights from Goodfellow, Bengio & Courville (2016) §6.1. Recorded in `book/reviews/mlp.md`. |

### Final 3 replacements merged in PR #52 (`558df6c`)

| Chapter | Removed `.webp` | Replacement `.svg` | Notes |
| --- | --- | --- | --- |
| `cross-entropy` | `cross-entropy/hui-belkin-librispeech.webp` | `cross-entropy/hui-belkin-librispeech.svg` | Labeled qualitative schematic SVG (no extracted empirical points); `checks/figures_part0_batch4.py` |
| `mle` | `mle/buja-regressor-distribution.webp` | `mle/buja-regressor-distribution.svg` | Original exact population OLS schematic SVG; `checks/figures_part0_batch4.py` |
| `mle` | `mle/kunstner-empirical-fisher.webp` | `mle/kunstner-empirical-fisher.svg` | Original synthetic linear least-squares 2×2 GD/NGD/EF vector-field and trajectory SVG; `checks/figures_part0_batch4.py` |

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

## Replacement traceability

From the baseline audit (`264` files: `217` `.webp`, `47` `.svg`) to `atlas/main` (`558df6c`: `218` files: `19` `.webp`, `199` `.svg`), all replacements and removals are recorded in `book/reviews/<chapter>.md` and in git history:

- `558df6c` — PR #52: Resolved last 5 non-optimizer Part 0 `.webp`s (3 replaced with scripted/qualitative SVGs via `checks/figures_part0_batch4.py`; 2 verified CC BY 4.0 and recorded in `book/reviews/`).
- `011f949` — PR #53: Replaced 11 Part 0 optimizer `.webp`s (`adam`, `sgd`) with scripted SVGs; verified `sgd/steps-vs-batch.webp` (JMLR CC BY 4.0).
- `9c9dcea` — PR #51: Replaced 7 Part 0 `.webp`s with scripted SVGs (batch 3).
- `18ca927` — PR #50: Replaced 8 remaining Part 5 empirical `.webp`s with labeled qualitative SVGs.
- `6d9a5de` — PR #49: Replaced 4 Part 0 `.webp`s with scripted SVGs.
- `ab102d0` — PR #48: Replaced 6 Part 0 `.webp`s with scripted SVGs (batch 2).
- `28c85a1` — PR #47: Replaced 18 Part 5 schematic/math `.webp`s with original SVGs.
- `8cc803e` — PR #46: Replaced remaining 20 Part 1 referenced `.webp`s with original SVGs.
- `163e020` — PR #45: Replaced `svm` and `kernels` referenced `.webp`s with original SVGs.
- `f97aa04` — PR #44: Resolved Part 8 and Part 5 batch 1 figure provenance.
- Prior merged PRs resolved Parts 2, 3, 4, 6, 7 and the 5 pilot replacements (PR #35).
