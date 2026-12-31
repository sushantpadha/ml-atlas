PASS. RAG, standard tier.

Checked BM25, the latent mixtures and gradient, the PopQA identity, and prefill and search costs with `checks/rag.py`. Corroborated the restored history and experimental numbers against the source pack and matching extracted pages.

Fixed the language about joint encoding, prefix posteriors and the transfer from retrieval hits to accuracy. Restored the retrieve-then-read history, BM25's length and negative-weight interpretation, DPR's in-batch comparison, the attribution test, the story-generation failure and the original RAG model comparison. The worked examples and tables survived the cut.

Minor items left unverified independently of the pack include the historical example's background links and the pinned DPR and Flan-T5 model outputs. The optional snapshot run was not repeated. The retrieval advice synthesises the cited experiments. The story-generation gradient interpretation is an application of the preceding derivation.

See the introduction, lexical and dense scoring, evidence conditions, latent-document model and evidence sections of `book/chapters/rag.mdx`.

- 2026-12-31 (#5): Replaced `gao23-fig3-citation-recall-precision.webp`, `lewis20-fig3-left-nq-em-by-k.webp`, and `karpukhin20-fig1-topk-by-train-size.webp` with original SVG diagrams. Removed unreferenced `liu23-fig5-20-docs-position.webp`. Updated captions to note redrawn provenance.
