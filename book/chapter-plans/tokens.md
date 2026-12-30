---
title: "Tokens"
part: 3
tier: full
status: reviewed
tour: true
map-parent: null
question: "What units does a transformer process after text or images enter it?"
essence: "A tokenizer or patchifier converts input into discrete tokens or image patches that the model can index as a sequence."
graph-edges:
  needs: [shapes]
  coveredBy: [embeddings]
  sameIdea:
    - { to: naive-bayes, why: "A bag of words drops the order that a token sequence keeps." }
    - { to: k-means, why: "A codebook turns each vector into the id of its closest entry." }
    - { to: shapes, why: "A wrong cut keeps the shape and changes which numbers share a row." }
research:
  pack: false
  sources: [vit, gpt2]
---

## Topics

- rows: Input units and sequence length
- pieces: Character, word and subword tokenisation
- names: Vocabulary indices
- patches: Image patchification
- limits: Limits of a fixed unit

## Old plan, to trim

Count the sequence under different splits. Tokenisers owns the round trip.
