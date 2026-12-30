# Part 5 findings

The owner decides on the first two lists.

## Topics the text lacks

- `soft-labels`: the old plan asks the appendix for a table of gradients at finite temperature. The appendix has the bound and no table. The pack has the table.

## Proposed text changes

- `magnitude.mdx:18`: say "equal and positive". With equal negative curvatures the ranking reverses.
- `factorisation.mdx:201`: once `low-rank` is written, link it for the truncation theorem and keep the weighted-input case here. `pca.mdx` proves the same theorem.
- `reverse-kl.mdx:22`: link `#/cross-entropy/direction`, which states the same support conditions.
- `precision.mdx:39-47` and `formats.mdx:46-48`: both state the half-gap threshold and the FP32 master copy. Let `formats` own the spacing and `precision` the master copy.
- `inheritance.mdx:64`: link `#/structured/shared` for the normalisation over kept channels.
- `fitnets.mdx:5` and `affinity.mdx:168`: link `families`. Both chapters need it, and neither names it.
- `clip-kd.mdx:25`: link `fitnets` for feature regression. The chapter needs it and does not name it.

## Plans outside this part

- `low-rank`: it should own the proof that truncation is the closest matrix of a given rank. `factorisation` leaves that to it.

## Open doubts

- `structured` is covered by `redundancy`, which only counts. The compaction proof is in `structured`, and its pack calls `structured` the survey of the pruning cluster. I did not move the edge.
- `affinity` needs `families`, `fitnets` needs `families` and `clip-kd` needs `fitnets`. No passage names these. I kept them because without them `families`, `fitnets`, `t-squared` and `kl` fall off the tour.
- I removed `generalises` from `crd` to `soft-labels`. The contrastive loss has no setting that gives soft-label distillation. `crd` now has `sameIdea` to `infonce` and `fixes` to `fitnets`.
- Three questions changed: `redundancy`, `soft-labels` and `affinity`. The old `redundancy` question asked what we can afford to shrink, which the chapter says counting cannot answer.
- The reasons on `on-policy` fixes, `structured` fixes and the new `sameIdea` edges have no `source`. They rest on the two chapters.

## Faults in cleaning.md

- Step 6 says to remove a `needs` the reader can do without. Removing one can drop a tour chapter off the tour. `tools/graph.ts` then fails on the last tour stop, with no mention of the edge. It can also reorder the tour without failing. Compare the tour numbers in `book/book-plan.md` with `main` after changing `needs`.
- Step 6 covers adding edges, rewriting a `why` and removing a `needs`. It does not say what to do when an edge of another kind is wrong.
- "Run `graph.ts`, then commit" is easy to get wrong when the output is cut short with a pipe. Say that the command must exit zero.
