---
title: "torch.compile"
part: 6
tier: standard
status: published
map-parent: triton
question: "When can graph compilation reduce PyTorch overhead?"
essence: "torch.compile records the tensor operations a Python function performs, guards the recording with checks on its assumptions and generates fused kernels from it. It helps when traffic or dispatch overhead that fusion removes limits the run, and graph breaks and new shapes cut the gain."
graph-edges:
  needs: [cuda-kernel, roofline]
  sameIdea:
    - { to: arithmetic-intensity, why: "Fusing a chain raises its arithmetic intensity: the operations stay and the bytes written and read again between them disappear." }
    - { to: profiling, why: "A profiler shows launch overhead as gaps between small kernels, and compiling removes some of it by fusing them into fewer launches." }
research:
  pack: false
  sources: [pytorch2, brrr, ampere]
---

## Topics

- eager: The cost of eager execution
- capture: Recording operations and reusing the record (main result)
- breaks: Graph breaks
- shapes: Compilation cost and changing shapes
- evidence: Measured speedups and their limits

## Left to other chapters

- arithmetic-intensity: operations per byte moved
- roofline: when arithmetic becomes the limit
- triton: the language its GPU kernels are written in
- profiling: finding dispatch gaps and traffic
- checkpointing: trading recomputation for stored activations
