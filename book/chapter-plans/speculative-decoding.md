---
title: "Speculative decoding"
part: 7
tier: standard
status: reviewed
map-parent: prefill-decode
question: "How can a small draft model reduce target-model decoding calls?"
essence: "A draft proposes tokens that the target checks in parallel while preserving the target distribution under the acceptance rule."
graph-edges:
  needs: [prefill-decode]
  sameIdea:
    - { to: monte-carlo, why: "Rejection sampling. Draw from an easy distribution and correct it so that the hard one comes out." }
  makesPractical:
    - { to: decoding, why: "Drafting several tokens with a small model and verifying in parallel cuts sequential decode steps without changing the target distribution.", source: speculative }
research:
  pack: false
  sources: [speculative, specsampling, blockwise, medusa]
---

## Topics

- guess: One token per pass
- rule: Acceptance and residual sampling
- speed: Expected speedup
- cost: Arithmetic, memory and batches
- drafts: Choosing the draft

## Old plan, to trim

Derive acceptance and residual sampling. Distinguish fewer target calls from changed sampling.
