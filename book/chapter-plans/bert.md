---
title: "BERT"
part: 3
tier: standard
status: reviewed
map-parent: block
question: "How can a transformer learn bidirectional text representations?"
essence: "BERT trains a bidirectional encoder with masked-token prediction and uses its contextual token representations downstream."
graph-edges:
  needs: [block, tokens, embeddings]
  coveredBy: [gpt]
  sameIdea:
    - { to: vit, why: "Both read one learned extra token to describe a whole input." }
    - { to: autoencoders, why: "Damage the input and learn to restore it." }
  tradesOff:
    - { to: gpt, why: "Bidirectional masked pretraining improves representation encoding at the cost of losing GPT's direct left-to-right generation.", source: bert }
research:
  pack: false
  sources: [bert, vit]
---

## Topics

- blank: Bidirectional context and the copying problem
- corrupt: Token selection and corruption
- loss: Masked-token prediction loss
- use: Input representations and downstream prediction
- evidence: Evidence from pre-training ablations

## Old plan, to trim

Score selected masked positions with bidirectional context. Contrast GPT's shifted targets.
