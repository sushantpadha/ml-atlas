---
title: "Byte pair encoding"
part: 3
tier: short
status: reviewed
map-parent: tokenisers
question: "How can a vocabulary represent common strings without giving every word its own id?"
essence: "BPE repeatedly merges frequent adjacent units, producing reusable subword units."
graph-edges:
  needs: [tokenisers]
  coveredBy: [embeddings]
  sameIdea:
    - { to: trees, why: "Both make the best local choice and never go back." }
research:
  pack: false
  sources: [bpe, gpt2]
---

## Topics

- merge: Learning the merge list
- replay: Applying the merge list

## Old plan, to trim

Trace training counts and replay merge ranks. Keep normalisation in tokenisers.
