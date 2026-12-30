# Part 3 findings

The owner decides on the first two lists.

## Topics the text lacks

- `embeddings`: co-occurrence factorisation and PMI, which the old plan had as the main result. Also analogies and geometry, symmetric scores under weight tying, and unigram tokens, hierarchical softmax and GloVe. See `book/packs/part-3-notes.md`.
- `positions`: that scores depending only on the offset force rotations (in `positions.md`). Also how to choose frequencies, length generalisation, relative biases beyond one sentence, and 2D positions.
- `linear-attention`: restricting which pairs are scored, the choice of feature map and the variance of random features, forgetting, and the hardness of approximating softmax.
- `decoding`: typical sequences, the hardness of finding the best string, the sampling error of Bayes risk, exact depth-first search, and tempering whole sequences.
- `moe`: the mixture likelihood and responsibilities, gradients through a discrete choice, design choices and communication cost.
- `vit`: what the attention maps show.

## Proposed text changes

- `sliding-window.mdx:70`: it sends the reader to `linear-attention` for how far windows retrieve. That text has no such discussion. Link only `long-context`.
- `sparse-attention.mdx:59`: it says `linear-attention` compares these methods with models that avoid pairwise scores. It does not. Say only that `linear-attention` avoids pairwise scores.
- `positions.mdx:109` and `:113`: the sentence about both printed numbers appears twice. Keep one.
- `heads.mdx:110-116` and `block.mdx:478-485`: both report head pruning. Keep the results in `heads` and link from `block`.
- `block.mdx:187` and `:587`, with `transformer-mlp.mdx:7` and `:103`: both give the exclusive-or case or the key-value memory view. Keep them in `transformer-mlp`.
- `rmsnorm.mdx:25` and `block.mdx:401`: the same rows and outputs. Keep them in `rmsnorm`.
- `heads.mdx:7` and `block.mdx:129`: the same two tokens (3,1) and (5,7). Keep one.
- `gpt.mdx:549` and `bert.mdx:83-85`: both give the corruption results. Keep them in `bert`.
- `masks.mdx:25` and `gpt.mdx:160`: the same masked softmax numbers. Keep them in `masks`.
- `positions.mdx:17-27` and `block.mdx:54-58`: both prove permutation equivariance. One should link the other.

## Plans outside this part

- `word2vec` (planned): it could own the co-occurrence result that `embeddings` lacks.

## Open doubts

- `sliding-window`, `sparse-attention`, `state-space-models` and `hybrids` have `coveredBy: [linear-attention]`. The text of `linear-attention` does not hold their argument. The edges are unchanged.
- `block` needs seven chapters. Its text derives several of their results again (masks, positions, the MLP). The edges are kept because a passage uses each.
- `attention` no longer needs `kernel-regression`, because section `kernel` derives local regression itself. To keep the tour order, `embeddings`, `softmax` and `kernel-regression` are now stops in `src/graph.ts`.
- `mla` now needs `heads` where it needed `gqa`, which its text uses only as a comparison. `gqa` is still its `map-parent`.
- The `tradesOff` edges `mla` to `gqa` and `bert` to `gpt` have no `source` now, because one source did not support both halves of the reason.

## Faults in cleaning.md

- Adding a stop can itself change the tour order. Keeping the order can take several stops.
- It does not say what to do with a `coveredBy` whose survey does not hold the chapter's argument.
