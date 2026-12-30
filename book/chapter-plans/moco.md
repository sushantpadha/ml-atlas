---
title: "MoCo"
part: 4
tier: standard
status: reviewed
map-parent: infonce
question: "How can a small batch supply many negatives?"
essence: "Queue keys across steps and update the key encoder slowly to limit drift."
graph-edges:
  needs: [infonce]
  coveredBy: [representation]
  tradesOff:
    - { to: simclr, why: "A momentum queue supplies many negatives without requiring SimCLR's huge single-step batch size.", source: moco }
research:
  pack: false
  sources: [moco]
---

## Topics

- cost: Negatives without backpropagation
- queue: A queue of past keys
- momentum: The momentum encoder
- queue-evidence: Measured returns on additional negatives
- step: One update and batch statistics

## Old plan, to trim

**Core.** A large candidate set normally requires encoding many images per update. A queue reuses old keys, and a slowly changing key encoder limits how much their coordinates drift.

**Form.** Heavy. Trace two updates and account for memory and age.

**Math.** With unit queries and detached keys use one current positive and K queued negatives. Update key parameters by m times old plus (1-m) times query parameters, 0<=m<1. Unroll to geometric weights. For K divisible by global batch B, replace B keys per step and retain K/B batches in Kd numbers.

**Resources.** MoCo pp. 2-4 secs. 3.1-3.3 Eqs. 1-2 and Algorithm 1 for update order and shuffled batch normalisation, p. 5 Fig. 3 for K.

**Figures.** Draw an eight-slot FIFO with B=2 and age labels before and after insertion.

**Boundaries.** Recall exponential averaging. Contrast SimCLR's live keys. Updating parameters never refreshes stored vectors.
