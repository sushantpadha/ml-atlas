---
title: "Pretraining data"
part: 7
tier: standard
status: reviewed
map-parent: null
question: "Which properties of a corpus matter beyond its token count?"
essence: "A pretraining corpus is whatever a selection rule keeps, so its quality can only be judged for a stated model, number of training tokens and set of tests. MinHash finds near copies among billions of pages without comparing every pair, because under a random hash two pages share their smallest value with probability equal to the overlap of their sets of short word runs."
graph-edges:
  needs: []
  coveredBy: [chinchilla]
  sameIdea:
    - { to: generalisation, why: "Near copies across a split turn a new question into an old one." }
    - { to: noise, why: "Both train on scraped web data, and the loss takes each example at face value: a boilerplate page counts as good text, and an unrecorded caption counts as wrong." }
research:
  pack: false
  sources: [fineweb, dedup, datastock, broder]
---

## Topics

- crawl: Web text and the filtering problem
- copies: Near-duplicate detection with MinHash (main result)
- alternatives: Exact substrings and other definitions of a copy
- taste: Quality filters
- mixtures: Comparing corpus mixtures at fixed token count
- supply: Supply of text and limits of the evidence

## Appendix

- minhash-mechanics: The banding procedure and clusters

## Left to other chapters

- chinchilla: how many training tokens a compute budget should buy
- scaling-after-chinchilla: what a repeated pass over the same data is worth
- contamination: what test questions in the corpus do to a benchmark score
- generalisation: training, validation and test sets
