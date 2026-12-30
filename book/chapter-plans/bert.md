---
title: "BERT"
part: 3
tier: standard
status: published
map-parent: block
question: "How can a transformer learn bidirectional text representations?"
essence: "BERT hides some input tokens and trains an encoder that reads both left and right to recover them, and its token rows then serve classification and labelling tasks. Its loss supplies no probability for a whole sentence, so it gives no direct way to generate text."
graph-edges:
  needs: [block, tokens, embeddings]
  coveredBy: [gpt]
  sameIdea:
    - { to: vit, why: "Both read one learned extra token to describe a whole input." }
    - { to: autoencoders, why: "Both damage the input and train a network to restore it." }
  tradesOff:
    - { to: gpt, why: "BERT reads context on both sides, and on SQuAD in its ablation did far better than left-to-right pretraining. It gives up the factorisation that lets GPT generate text." }
research:
  pack: false
  sources: [bert, vit]
---

## Topics

- blank: Bidirectional context and the copying problem (main result)
- corrupt: Token selection and corruption
- loss: Masked-token prediction loss
- use: Input representations and downstream prediction
- evidence: Evidence from pre-training ablations

## Left to other chapters

- gpt: left-to-right factorisation, and why masked conditionals need not form one distribution
- embeddings: the input lookup table
- block: the encoder block
- vit: the class-token readout for images
- masks: how keys are excluded from the softmax
