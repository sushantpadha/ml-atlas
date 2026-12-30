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
- `flashattention.mdx:71-78`: the traffic Theta(N d_h + N^2) of standard attention needs M >= d_h^2. Below that, the matrix-product lower bound is larger than N^2. The text allows d_h <= M.

## Plans outside this part

None. The part-plan of Part 3 changes because `tensor-parallel` now needs `block`.

## Open doubts

`coveredBy` edges that look wrong. I kept them, since step 6 of `cleaning.md` does not say to remove one.

- `zero` covers `interconnects`, `collectives`, `data-parallel`, `tensor-parallel`, `pipeline-parallel` and `expert-parallel`. Its text holds none of their arguments. `collectives` proves the all-reduce bound itself, and `zero` cites it. The old plan meant `zero` to be a survey of distributed training. Only `fsdp` rests on it.
- `profiling` covers nine hardware and CUDA chapters. Its text holds a method of measurement, not their arguments.
- `gpu-tiled-matmul` covers the CUDA chapters. Its text uses their facts and does not prove them.
- `moe` covers `expert-parallel`. The `moe` text mentions experts on different chips and capacity, and nothing about the exchange.
- `precision` is covered by `ptq`, which it does not rely on. Check `accumulation` under `precision`, and `checkpointing` under `backprop` and `precision`.
- I added no `coveredBy` for `attention-io` and `attention-matrix`. They make their own arguments, although the old `flashattention` plan listed them.

`needs` and other edges to settle.

- `interconnects` now needs nothing. Its use of the memory chapter was one comparison of rates.
- `gpu-tiled-matmul` needs `naive-matmul` but restates its count.
- `cuda-kernel` needs `warps` only for side remarks on lanes and block sizes.
- `simt` needs `cpu-gpu` for motivation only.
- `attention-io` uses the roofline without needing it.
- `occupancy` with `profiling` is a weak `sameIdea`.

Two owners.

- `cuda-blocks` and `synchronisation` both state that every thread of a block must reach the same barrier.

Numbers.

- The `zero` notes hold two derived figures that nobody has checked: operations per byte for three ways of splitting, and 1466 tokens per GPU under full overlap.

## Faults in cleaning.md

- Step 6 says how to remove a `needs` and rewrite a `why`. It does not say what to do with a `coveredBy` that is false, or a `source` that does not support its `why`. The edge `online-softmax` `makesPractical` `flashattention` cited a page that mentions neither. I changed the source to `flash`.
- "Keep or drop" has no rule for an old frame that planned a different chapter from the one written, such as the survey in the `zero` plan.
