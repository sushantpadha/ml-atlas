---
title: "Retrieval-augmented generation"
part: 7
tier: standard
status: reviewed
map-parent: long-context
question: "How can a model answer from a text it was not trained on, and how do we tell that it did?"
essence: "Rank passages against the question and test retrieval, correctness and support separately."
graph-edges:
  needs: [long-context, infonce, metrics]
  coveredBy: [long-context]
  sameIdea:
    - { to: clip, why: "Two encoders score passages against a question, so passages can be encoded before the question arrives." }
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
- conditions: Three evidence conditions
- latent: The latent-document model
- prompt: Passages in a prompt
- evidence: Evidence
- limits: Limits
- cost: Cost of sending more passages
- latent-gradient: Appendix: The gradient of a latent passage
- decoding: Appendix: Training and decoding with a latent passage
- comparisons: Appendix: Measured retrieval comparisons
- distractors: Appendix: Distracting and contradicting passages
- passage-cost: Appendix: Prefill, cache and search costs
