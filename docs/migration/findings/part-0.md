# Part 0 findings

The owner decides on the first two lists.

## Topics the text lacks

- `gradients`: vanishing and exploding gradients. The text has clipping and sends the reader to `initialisation` and `residual` for small gradients.
- `mle`: likelihood ratio tests. The pack says no source was opened.

## Proposed text changes

- `factorisation.mdx:73`: once `low-rank` is written, link it for the Frobenius optimality and keep only the weighted proof. `pca.mdx:71` already leaves the theorem to `low-rank`, after giving its own proof.

## Plans outside this part

- `linear`: its `sameIdea` to `projections` is about the span of several features. That is now `least-squares`, since `projections` covers one line.

## Open doubts

- Tour order. `sgd` and `mle` now need `variance`, so it moves from stop 14 to stop 9. The bound in `sgd` assumes bounded variance, and `mle` uses covariances. Undo both needs to keep the old order.
- `decay` needs `warmup`, and no passage uses it (`decay.mdx:93` only compares). It stays, because without it `warmup` falls to the end of the route and `tools/graph.ts` fails.
- `dot.mdx`, section `high`, uses expectation and variance. No need was added, as it would put three probability chapters before `dot` on the tour.
- The needs of `dot` and `matmul` on `shapes` rest on small passages: a broadcast in the code of `dot`, and batch axes in `matmul`.
- `least-squares`: `linear` already proves the projection, the normal equations and uniqueness, and tells the history. The chapter has little of its own.
- Newton's method is in `gradients`, and also a topic of `curvature`, because `adam.mdx` links `curvature` for it.
- `curvature` is `coveredBy` `gradients`, which gives conditioning one sentence. `sgd` treats it at more length.
- `sgd` and `adam` repeat parts of `momentum`, `decay`, `adamw` and `warmup`. These are survey and satellite, so no cut is proposed.
- `momentum`, `decay`, `adamw` and `warmup` list only `mml` in `research.sources`, though their texts cite other works.
- The planned topics add more than the old one-line plans. Check `newton` in `curvature`, `densities` in `bayes`, and `conjugate` and `parameterisation` in `priors-map`.

## Faults in cleaning.md

- Step 6 does not say that `needs` sets the tour order (`src/graph.ts`). Adding a need can renumber stops. Dropping one can fail `tools/graph.ts`, which wants the route to end at `results`.
- Keep or drop does not say whether a list of textbook pages counts under rule 3. The pages that no text or pack had are kept, under "Textbook pages from the old plan" in the packs of `adam`, `cross-entropy`, `mle` and `sgd`.
