# Part 1 findings

The owner decides on the first two lists.

## Topics the text lacks

- `generalisation`: the stability bound for smooth non-negative losses. The pack holds it, in section 5.
- `logistic`: the reject option, which the owner's notes ask for. It is now in section 15 of the pack.
- `logistic`: the equations of the high-dimensional regime as an appendix. The text gives their results only.

## Proposed text changes

- `metric-learning.mdx:90-102`: cut FaceNet's LFW result and its mining, and link `triplet`, which owns them. Keep Hermans. `part-4.md` asks for the same.
- `logistic.mdx:309-311`: cut the Efron and Ng-Jordan comparisons to a sentence each and link `discriminative-generative`, which holds both.

## Plans outside this part

None.

## Open doubts

- `recipe` is covered by `generalisation`, which needs `recipe` and proves none of its results. The edge comes from the anchor table in `dropped.md`, so it stays.
- `discriminative-generative` is covered by `logistic`, but the log loss proposition and the sample comparison are in the satellite. Same source, so it stays.
- `kernel-regression` is covered by `attention`, but it proves its own result and `attention` needs it. Same source, so it stays.
- `bias-variance-tradeoff` proves the decomposition and `generalisation` states it and links. `coveredBy` says the reverse.
- `pca` proves Eckart-Young. Its text says `low-rank` treats the theorem alone, and `low-rank` is unwritten.
- `k-means` needs `nearest-neighbours`. Only the words "nearest centre" use it.
- `src/graph.ts` has three new stops, `embeddings`, `softmax` and `kernels`. They only keep the tour order after `kernel-regression` stopped needing `kernels`.

## Faults in cleaning.md

- It does not say what to do with a `coveredBy` edge from the anchor table that does not fit its meaning in `graph-edges.md`.
- Step 6: one new stop can move a chapter earlier. Keeping the order here took three. Compare `route` from `src/graph.ts`, not only the last stop.
- Step 6: "a finished plan" can mean a pilot or a plan with status `done`. I took it as a pilot and changed no edge of a `done` plan.
- Step 4: `kernels` proves its idea in two sections, `valid` and `representer`. The step does not say which to mark.
