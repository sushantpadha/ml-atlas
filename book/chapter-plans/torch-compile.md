---
title: "torch.compile"
part: 6
tier: standard
status: reviewed
map-parent: triton
question: "When can graph compilation reduce PyTorch overhead?"
essence: "Compilation captures operations and can fuse kernels, reducing launches and intermediate memory traffic."
graph-edges:
  needs: [triton]
  sameIdea:
    - { to: arithmetic-intensity, why: "Fusion keeps the operations and removes bytes." }
    - { to: profiling, why: "Gaps between many small kernels point to launch overhead." }
research:
  pack: false
  sources: [pytorch2, brrr, ampere]
---

## Topics

- eager: The cost of eager execution
- capture: Recording operations and reusing the record
- breaks: Graph breaks
- shapes: Compilation cost and changing shapes
- evidence: Measured speedups and their limits

## Old plan, to trim

Trace graph capture, fusion and breaks. Profiling checks the generated work.
