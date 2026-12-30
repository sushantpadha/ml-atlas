---
title: "Sequence distillation"
part: 5
tier: standard
status: reviewed
map-parent: families
question: "Can a teacher supply a simpler translation target?"
essence: "Train on complete sequences selected by the teacher."
graph-edges:
  needs: [families, gpt]
  coveredBy: [on-policy]
research:
  pack: false
  sources: [seqkd]
---

## Topics

- modes: The distribution over strings
- tree: Greedy decoding and beam search
- factor: Decomposition over prefixes
- collapse: Sequence-level and word-level distillation
- evidence: Translation results

## Old plan, to trim

**Core.** A translation teacher assigns probability to many acceptable strings. Replacing that distribution with one complete teacher translation turns distillation into ordinary supervised training and discards the other modes.

**Form.** Heavy. Work a two-step tree and compare greedy and beam outputs.

**Math.** Factor q(y|x) over tokens through EOS. Expand expected sequence negative log likelihood under teacher p into conditional cross-entropies weighted by teacher prefix probabilities. Replace p by a point mass on a beam candidate to recover token NLL on that string. Contrast word KD on reference prefixes.

**Resources.** [seqkd](https://arxiv.org/pdf/1606.07947) pp. 3-4 secs. 3.1-3.2 Eq. 3 for the approximation, p. 7 Table 1 for decoding comparisons.

**Figures.** Draw a tree where the most likely first word misses the best complete string.

**Boundaries.** Recall GPT and decoding. Beam search need not find the mode. Keep prefix mismatch for on-policy.
