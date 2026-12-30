---
title: "Reasoning traces"
part: 5
tier: standard
status: reviewed
map-parent: sequence-kd
question: "What can an intermediate solution teach?"
essence: "Training on worked steps supplies targets before the final answer, including any mistakes in the trace."
graph-edges:
  needs: [sequence-kd]
  coveredBy: [on-policy]
research:
  pack: false
  sources: [traces]
---

## Topics

- answer: Rationales as a training target
- targets: Multi-task and concatenated objectives
- count: Supervised and decoded tokens
- evidence: Benchmark results
- audit: Correct answers with invalid steps

## Old plan, to trim

**Core.** An answer gives no direct supervision for intermediate choices. A worked rationale adds targets, but fluent wrong steps can become training labels too. Test whether the benefit survives without a supplied rationale at inference.

**Form.** Light. Compare answer-only, auxiliary and concatenated targets.

**Math.** Write the auxiliary objective as label NLL plus lambda times rationale NLL with distinct task prompts. Contrast joint generation p(r|x)p(y|x,r). Count supervised tokens and hold the evaluation input fixed. Audit correct answers with invalid steps separately.

**Resources.** [traces](https://arxiv.org/pdf/2305.02301) p. 4 sec. 3.2 Eqs. 1-4 for training targets, p. 9 Eq. 5 and Table 2 for the concatenated control.

**Figures.** Draw the two conditional graphs and mark which tokens must be decoded at test time.

**Boundaries.** Recall sequence-kd. Chain-of-thought covers prompting. Imitating a rationale cannot establish that it caused the teacher's answer.
