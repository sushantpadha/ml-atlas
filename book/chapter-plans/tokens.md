---
title: "Tokens"
part: 3
tier: full
status: reviewed
tour: true
map-parent: null
question: "What units does a transformer process after text or images enter it?"
essence: "Text is cut into pieces from a fixed list and an image into square patches of a fixed size, and each becomes one row of the model's input. Smaller units give more rows, and full self-attention, which scores every ordered pair of rows, costs the square of their number."
graph-edges:
  needs: [shapes]
  coveredBy: [embeddings]
  sameIdea:
    - { to: naive-bayes, why: "Both cut a text into units from a fixed list. Naive Bayes uses only which units occur and how often, while a token sequence keeps their order." }
    - { to: k-means, why: "A k-means codebook also turns continuous input into ids from a fixed list, by replacing each vector with the index of its closest centre." }
    - { to: shapes, why: "In both, a wrong operation returns an array of the right shape with the wrong contents, so a shape test cannot catch it." }
research:
  pack: false
  sources: [vit, gpt2]
---

## Topics

- rows: Input units and sequence length
- pieces: Character, word and subword tokenisation (main result)
- names: Vocabulary indices
- patches: Image patchification
- limits: Limits of a fixed unit

## Left to other chapters

- embeddings: turning an id into a learned row, and the linear projection of a patch
- tokenisers: normalisation, decoding back to text and choosing among several cuts of one word
- bpe: learning the list of pieces from pair counts
- masks: keeping padding positions out of attention
- vit: what a change of patch size costs in an image encoder
