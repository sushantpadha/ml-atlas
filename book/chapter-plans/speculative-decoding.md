---
title: "Speculative decoding"
part: 7
tier: standard
status: published
map-parent: prefill-decode
question: "How can a small draft model reduce target-model decoding calls?"
essence: "A small draft model proposes several tokens and the large model checks them in one pass, accepting or replacing them so that the output has exactly the distribution of the large model. It saves time only if the draft is cheap and often accepted and the large model would otherwise leave arithmetic units idle."
graph-edges:
  needs: [prefill-decode]
  sameIdea:
    - { to: sampling, why: "Both draw from an easier distribution. Rejection sampling redraws until a proposal is accepted, and here one rejection ends with a draw from what the target still lacks." }
  makesPractical:
    - { to: decoding, why: "Drafting several tokens with a small model and verifying in parallel cuts sequential decode steps without changing the target distribution.", source: speculative }
research:
  pack: false
  sources: [speculative, specsampling, blockwise, medusa]
---

## Topics

- guess: One token per pass
- rule: Acceptance and residual sampling (main result)
- speed: Expected speedup
- cost: Arithmetic, memory and batches
- drafts: Choosing the draft

## Left to other chapters

- prefill-decode: why a decoding step for one request leaves arithmetic units idle
- decoder-sampling: temperature and truncation of the target distribution
- kv-cache: the cached keys and values that are cut back after a rejection
- continuous-batching: scheduling many requests in one batch
