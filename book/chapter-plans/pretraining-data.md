---
title: "Pretraining data"
part: 7
tier: standard
status: reviewed
map-parent: null
question: "Which properties of a corpus matter beyond its token count?"
essence: "Coverage, duplication, quality, licensing and contamination change what training can teach and how results should be read."
graph-edges:
  needs: []
  coveredBy: [chinchilla]
  sameIdea:
    - { to: generalisation, why: "Near copies across a split turn a new question into an old one." }
    - { to: noise, why: "Both train on scraped web data, where a filter decides what counts as a good example." }
research:
  pack: false
  sources: [fineweb, dedup, datastock, broder]
---

## Topics

- crawl: Web text and the filtering problem
- copies: Near-duplicate detection with MinHash
- alternatives: Exact substrings and other definitions of a copy
- taste: Quality filters
- mixtures: Comparing corpus mixtures at fixed token count
- supply: Supply of text and limits of the evidence

## Appendix

- minhash-mechanics: The banding procedure and clusters

## Old plan, to trim

Track filtering, deduplication and usable tokens. Contamination targets evaluation overlap.
