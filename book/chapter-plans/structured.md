---
title: "Structured pruning"
part: 5
tier: full
status: reviewed
tour: true
map-parent: redundancy
question: "Why can sparse weights leave runtime unchanged?"
essence: "Removing a feed-forward channel or attention head, with the matrix rows and columns that write and read it, leaves smaller dense matrices that compute exactly what the network with that unit switched off computed, given an elementwise activation and heads with private query, key and value maps. Cutting a coordinate of the residual stream also needs layer norm over the coordinates that remain."
graph-edges:
  needs: [redundancy, heads]
  coveredBy: [redundancy]
  fixes:
    - { to: magnitude, why: "Zeroing scattered weights leaves every matrix its old shape, so a dense multiply does the same work. Removing whole heads or channels makes the matrices themselves smaller." }
research:
  pack: true
  sources: [prunedheads, tiny, tiny-supp, repo, obd, han, li-filters, lottery, liu-rethink, blalock20, voita19, concrete, cofi, ampere, murphy]
---

## Topics

- why: Dense matrix shapes and pruning
- cost: Parameter counts and dense arithmetic
- selection: Pruning scores and initialisation controls
- channel: Feed-forward channel compaction (main result)
- head: Attention head compaction
- shared: Compaction of the residual stream
- choose: Head importance and learned gates
- evidence: Learned dimensions and measured throughput
- limits: Limits and open questions

## Appendix

- curvature: Diagonal curvature
- counting-code: Parameter counting in the release

## Left to other chapters

- redundancy: the block ledger and the lengths at which attention dominates
- magnitude: the loss change from deleting one weight
- lottery: the reset experiment and the networks where it fails
- learned-masks: the random gate, its open probability and the size penalty
- inheritance: copying chosen slices of a teacher by rule or by gate
- affinity: the distillation loss that fits the compact student
- heads: how multi-head attention is computed
