# Part 1 findings

The owner decides on the first two lists.

## Topics the text lacks

- `generalisation`: the stability bound for smooth non-negative losses. The pack holds it, in section 5.
- `logistic`: the equations of the high-dimensional regime as an appendix. The text gives their results only.

## Proposed text changes

- `metric-learning.mdx:90-102`: cut FaceNet's LFW result in line 90 and its mining in lines 94-102, and link `triplet`. Keep the unit-length sentences in line 90, all of line 92 and Hermans in line 102. `triplet.mdx:61` has the 99.63% but not the 98.87%.
- `logistic.mdx:309-311`: cut the Efron and Ng-Jordan comparisons to a sentence each and link `discriminative-generative`, which holds both. Move the Ng-Jordan figure at line 313 there, since that chapter lacks it.
- `trees.mdx:122-126`: cut the variance formula for correlated trees to a link to `variance`, which proves it at `variance.mdx:115`.
- `bias-variance-tradeoff.mdx:64`: cut the same formula to the same link.
- `generalisation.mdx:298`: cut the minimum-norm risk formula. `double-descent.mdx:43` keeps it.

## Plans outside this part

None.

## Open doubts

None. The review settled them.

## Faults in cleaning.md

- It does not say what to do with a `coveredBy` edge from the anchor table that does not fit its meaning in `graph-edges.md`.
- Step 6: one new stop can move a chapter earlier. Keeping the order here took three. Compare `route` from `src/graph.ts`, not only the last stop.
- Step 6: "a finished plan" can mean a pilot or a plan with status `done`. The step should say which.
- Step 4: `kernels` proves its idea in two sections, `valid` and `representer`. The step does not say which to mark.
