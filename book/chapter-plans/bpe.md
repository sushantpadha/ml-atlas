---
title: "Byte pair encoding"
part: 3
tier: short
status: reviewed
map-parent: tokenisers
question: "How can a vocabulary represent common strings without giving every word its own id?"
essence: "Byte pair encoding builds a vocabulary by repeatedly merging the most frequent adjacent pair of symbols in a corpus, and cuts a new word by replaying those merges in order. The method is greedy, so its list need not be the best one of that size."
graph-edges:
  needs: [tokens]
  coveredBy: [embeddings]
  sameIdea:
    - { to: trees, why: "Both make the best local choice and never go back." }
research:
  pack: false
  sources: [bpe, gpt2]
---

## Topics

- merge: Learning the merge list (main result)
- replay: Applying the merge list

## Left to other chapters

- tokens: why text is cut into pieces and what a fallback costs in rows
- tokenisers: scoring whole cuts by probability, and what bytes cost in other scripts
- embeddings: the learned row for each entry of the list
