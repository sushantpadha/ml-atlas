# Part 0 findings

The owner decides on the first two lists.

## Topics the text lacks

- `gradients`: vanishing and exploding gradients. The text has clipping and sends the reader to `initialisation` and `residual` for small gradients.
- `mle`: likelihood ratio tests. The pack says no source was opened.

## Proposed text changes

- `factorisation.mdx`, section `weighted`: once `low-rank` is written, cut the proof of "Truncation" and link it. Keep the proof in `pca`, which its variance result needs.
- `monte-carlo.mdx:39`: cut the proof of the unbiased sample variance. `variance` owns it.
- `sgd.mdx:402`: cut the variance of sampling without replacement. `variance` owns it.
- `cross-entropy.mdx:142`: cut the KL triangle example. `kl` owns it.

## Planned chapters to merge or drop

- `least-squares`: `linear` proves all of it.
- `projections`: `dot` and `linear` nearly cover it.
- `statistical-bias-variance`: its main result is identity 4 at `variance.mdx:41`.

## Plans outside this part

- `linear`: its `sameIdea` to `projections` is about the span of several features. That is now `least-squares`, since `projections` covers one line.

## Open doubts

None. The review settled them. `variance` moves from tour stop 14 to 9, because `sgd` and `mle` use it.

## Faults in cleaning.md

- Keep or drop does not say whether a list of textbook pages counts under rule 3. The pages that no text or pack had are kept, under "Textbook pages from the old plan" in the packs of `adam`, `cross-entropy`, `mle` and `sgd`.
