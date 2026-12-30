# Part 5 findings

The owner decides on the first two lists.

## Topics the text lacks

- `soft-labels`: the old plan asks the appendix for a table of gradients at finite temperature. The appendix has the bound and no table. The pack has the table.

## Proposed text changes

- `magnitude.mdx:18`: say "equal and positive". With equal negative curvatures the ranking reverses.
- `factorisation.mdx:201`: once `low-rank` is written, link it for the truncation theorem and keep the weighted-input case here. `pca.mdx` proves the same theorem.
- `reverse-kl.mdx:22`: link `#/cross-entropy/direction`, which states the same support conditions.
- `formats.mdx:46-48`: shorten the FP32 master copy passage and link `#/precision/vanish`. `precision` comes first and owns it.
- `inheritance.mdx:64`: link `#/structured/shared` for the normalisation over kept channels.

## Plans outside this part

- `low-rank`: it should own the proof that truncation is the closest matrix of a given rank. `factorisation` leaves that to it.

## Open doubts

None. The review settled them.

## Faults in cleaning.md

- Step 6 says to remove a `needs` the reader can do without. Removing one can drop a tour chapter off the tour. `tools/graph.ts` then fails on the last tour stop, with no mention of the edge. It can also reorder the tour without failing. Compare the tour numbers in `book/book-plan.md` with `main` after changing `needs`.
- Step 6 covers adding edges, rewriting a `why` and removing a `needs`. It does not say what to do when an edge of another kind is wrong.
- "Run `graph.ts`, then commit" is easy to get wrong when the output is cut short with a pipe. Say that the command must exit zero.
