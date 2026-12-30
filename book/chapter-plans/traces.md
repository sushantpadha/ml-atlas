---
title: "Reasoning traces"
part: 5
tier: standard
status: reviewed
map-parent: sequence-kd
question: "What can an intermediate solution teach?"
essence: "A student can learn from a teacher's written reasoning as a second target, selected by its own prompt, so that it never has to generate the reasoning at test time. On four benchmarks this beat training on labels alone, which putting the reasoning before the answer did not do consistently, and neither method checks that the reasoning is correct."
graph-edges:
  needs: [gpt]
  coveredBy: [on-policy]
research:
  pack: false
  sources: [traces]
---

## Topics

- answer: Rationales as a training target
- targets: Multi-task and concatenated objectives (main result)
- count: Supervised and decoded tokens
- evidence: Benchmark results
- audit: Correct answers with invalid steps

## Left to other chapters

- chain-of-thought: eliciting written reasoning and whether it shows how the answer was found
- sequence-kd: what training on one string from the teacher leaves out
- on-policy: errors after prefixes the model wrote itself
