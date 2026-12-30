---
title: "Tensor parallelism"
part: 6
tier: standard
status: published
map-parent: collectives
question: "How can one layer span several GPUs?"
essence: "Tensor parallelism splits each pair of matrices in a transformer layer across Y GPUs, the first by outputs and the second by inputs, so only the narrow result is all-reduced, once in each pass. With 16-bit activations, arithmetic outlasts these transfers only while Y is below about FW/C, for hidden width F, link bandwidth W and compute rate C, which usually keeps the split inside one server."
graph-edges:
  needs: [collectives, matmul, block]
  sameIdea:
    - { to: online-softmax, why: "A loss over a vocabulary split across GPUs combines each part's maximum and sum of exponentials as online softmax combines tiles, so no GPU gathers all the scores." }
research:
  pack: false
  sources: [megatron, meshtf, scaling-gpus, llama3, zero-paper]
---

## Topics

- cut: Splitting a matrix
- pair: Pairing column and row splits (main result)
- reach: The communication limit on the number of GPUs
- details: Embeddings, normalisation and dropout

## Left to other chapters

- collectives: the all-reduce and its traffic
- data-parallel: keeping whole copies of the model
- pipeline-parallel: splitting between layers
- zero: sharding the training state instead
- expert-parallel: placing whole experts on GPUs
- online-softmax: combining partial softmax statistics
