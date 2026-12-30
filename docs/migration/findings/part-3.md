# Part 3 findings

The owner decides on the first two lists.

## Topics the text lacks

- `embeddings`: co-occurrence factorisation and PMI, which the old plan had as the main result. Also analogies and geometry, symmetric scores under weight tying, and unigram tokens, hierarchical softmax and GloVe. See `book/packs/part-2-notes.md`.
- `positions`: that scores depending only on the offset force rotations (in `positions.md`). Also how to choose frequencies, length generalisation, relative biases beyond one sentence, and 2D positions.
- `linear-attention`: restricting which pairs are scored, the choice of feature map and the variance of random features, forgetting, and the hardness of approximating softmax.
- `decoding`: typical sequences, the hardness of finding the best string, the sampling error of Bayes risk, and exact depth-first search.
- `moe`: the mixture likelihood and responsibilities, gradients through a discrete choice, design choices and communication cost.
- `vit`: what the attention maps show.

## Proposed text changes

- `sliding-window.mdx:70`: it sends the reader to `linear-attention` for how far windows retrieve. That text has no such discussion. Link only `long-context`.
- `sparse-attention.mdx:59`: it says `linear-attention` compares these methods with models that avoid pairwise scores. It does not. Say only that `linear-attention` avoids pairwise scores.
- `heads.mdx:110-116` and `block.mdx:478-485`: both report head pruning, which `structured.mdx:185-192` owns. Shorten both and link there.
- `block.mdx:168-177`: cut the two-unit solution of exclusive or, which `transformer-mlp` has. Keep the corollary at `block.mdx:164-166`, since `transformer-mlp.mdx:9` needs it. Keep the memory appendix, since `transformer-mlp.mdx:103` sends readers there.
- `rmsnorm.mdx:25` and `block.mdx:401`: the same rows and outputs. Keep them in `rmsnorm`.
- `heads.mdx:7` and `block.mdx:129`: the same two tokens (3,1) and (5,7). Keep them in `heads`.
- `gpt.mdx:546-553` and `bert.mdx:83`: both give the corruption results, and the table in `gpt` is fuller. Move the table to `bert` before cutting it from `gpt`.
- `masks.mdx:25`, `gpt.mdx:160` and `block.mdx:66`: three copies of the masked softmax point. Keep it in `masks`.
- `positions.mdx:113`: delete it. The same sentence at `:109` belongs to the code block.
- `positions.mdx:17-27` and `block.mdx:54-58`: both prove permutation equivariance. `positions` keeps the proof for attention. `block` cites it and proves the stack.

## Plans outside this part

- `word2vec` (planned, Part 2): it has `coveredBy: [embeddings]`, whose text does not hold its argument. Remove the edge.
- `word2vec`: it could own the co-occurrence result that `embeddings` lacks.
- `kv-cache.md:53` (Part 7): it names `linear-attention` as the owner of how far windows reach. `sliding-window` owns it.

## Open doubts

None. The review settled them.

## Faults in cleaning.md

- Adding a stop can itself change the tour order. Keeping the order can take several stops.
- It does not say what to do with a `coveredBy` whose survey does not hold the chapter's argument.
