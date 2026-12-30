---
title: "Sequence distillation"
part: 5
tier: standard
status: reviewed
map-parent: families
question: "Can a teacher supply a simpler translation target?"
essence: "Sequence-level distillation trains the student, as on ordinary data, on the one string that a beam search in the teacher returns for each input. The best fit to that target is the single string and not the teacher's distribution, yet in the original translation experiments it improved greedy decoding more than word-level targets did."
graph-edges:
  needs: [soft-labels, gpt]
  coveredBy: [on-policy]
research:
  pack: false
  sources: [seqkd]
---

## Topics

- modes: The distribution over strings
- tree: Greedy decoding and beam search
- factor: Decomposition over prefixes
- collapse: Sequence-level and word-level distillation (main result)
- evidence: Translation results

## Left to other chapters

- decoding: greedy decoding, beam search and what they miss
- soft-labels: matching one teacher distribution per input
- kl: the divergence between two distributions over strings
- reverse-kl: which direction of divergence a limited student should use
- on-policy: training on prefixes that the student writes
