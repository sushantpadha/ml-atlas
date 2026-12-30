# Part 6 findings

The owner decides on the first two lists. Line numbers are those of the text at the time of cleaning.

## Topics the text lacks

- `gpu-tiled-matmul`: a proof of the traffic lower bound, the schedule that attains it, and the history of blocked algorithms. The text does not state the bound. `cache-tiled-matmul`, section `which`, states it without proof.
- `flashattention`: a proof that its traffic is optimal (Saha and Ye), the block-sparse variant, and the bound with fast matrix multiplication.
- `roofline`: the energy side and the worked counts for coalescing and occupancy that the old plan put in an appendix.

The results behind these are in `book/packs/part-6-notes.md` or `book/packs/roofline.md`.

## Proposed text changes

- `naive-matmul.mdx:45`: the guide cited is right, the section is not. Write §9.2.1 for §10.2.1. `coalescing` already says §9.2.1.
- `throughput.mdx:102`: the trade between batch size and progress towards a loss belongs to `sgd`, section `batch-size`. `effective-batch` is about contrastive negatives.
- `flashattention.mdx:71-78`: the traffic Theta(N d_h + N^2) of standard attention needs M >= d_h^2, up to constants. Below that, with N much larger than d_h, ordinary matrix products need more than N^2 accesses. The text allows d_h <= M.
- `checkpointing.mdx:38-46`: cut the second proof of the segment count and link `backprop`, which proves it (`backprop.mdx:310-312`).
- `warps.mdx:5`: cut how a block's threads are numbered into warps and link `simt`, which owns it (`simt.mdx:27`).
- `gpu-tiled-matmul.mdx:41-45`: cut the derivation of 2n^3/b and link `arithmetic-intensity`, which owns it.
- `cuda-blocks.mdx:56`: shorten the barrier rule and link `synchronisation`, which owns it.

## Plans outside this part

None. Part-plans of other parts change only because of new `needs`.

## Open doubts

None. The review settled them.

## Faults in cleaning.md

- Step 6 says how to remove a `needs` and rewrite a `why`. It does not say what to do with a `coveredBy` that is false, or a `source` that does not support its `why`. The edge `online-softmax` `makesPractical` `flashattention` cited a page that mentions neither. I changed the source to `flash`.
- "Keep or drop" has no rule for an old frame that planned a different chapter from the one written, such as the survey in the `zero` plan.
