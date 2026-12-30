---
title: "Retrieval-augmented generation"
part: 7
tier: standard
status: reviewed
map-parent: long-context
question: "How can a model answer from a text it was not trained on, and how do we tell that it did?"
essence: "Retrieval-augmented generation ranks passages against a question and gives only the best few to a language model. The model can still answer from its weights, so whether a supporting passage was found, whether the answer is correct and whether the cited text supports it are measured separately."
graph-edges:
  needs: [long-context, infonce]
  coveredBy: [long-context]
  sameIdea:
    - { to: clip, why: "Two encoders score passages against a question, so passages can be encoded before the question arrives." }
    - { to: metrics, why: "The hit rate at K is recall at K for retrieval, the share of questions with at least one supporting passage among the first K." }
  tradesOff:
    - { to: long-context, why: "Selecting a few passages avoids processing the whole collection at the risk of missing the supporting passage." }
research:
  pack: true
  sources: [rag, dpr, bm25, dpr-replication, beir, fid, alce, lostmiddle, popqa, noise-rag, conflicts, ais, realm]
---

## Topics

- library: From long prompts to retrieval
- lexical: Lexical scoring
- dense: Dual-encoder scoring
- conditions: Three evidence conditions (main result)
- latent: The latent-document model
- prompt: Passages in a prompt
- evidence: Evidence
- limits: Limits
- cost: Cost of sending more passages

## Appendix

- latent-gradient: The gradient of a latent passage
- decoding: Training and decoding with a latent passage
- comparisons: Measured retrieval comparisons
- distractors: Distracting and contradicting passages
- passage-cost: Prefill, cache and search costs

## Left to other chapters

- long-context: the cost of a long prompt and the use of facts inside it
- infonce: the contrastive loss that trains a dual encoder
- clip: two encoders trained on pairs and scored by a dot product
- metrics: recall at K and ranking with several relevant items
- em: posterior weights of a hidden choice
- agents-tools: searches that depend on earlier results, and hostile text
