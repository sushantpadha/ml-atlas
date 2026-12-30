---
title: "The frontier today"
part: 7
tier: short
status: published
map-parent: null
question: "How should we report the current leading models?"
essence: "On 29 December 2026 the leading closed models published no weight or training token counts in the documents opened, while some open models published enough for a rough estimate of pretraining compute. A claim that one model leads needs the model version, date, benchmark version, reasoning effort and tester, and several gaps between leaders are small."
graph-edges:
  needs: [evaluation]
  coveredBy: [evaluation]
  sameIdea:
    - { to: compute-milestones, why: "Both read dated systems through what their developers disclosed, and mark which numbers an outsider estimated." }
    - { to: reasoning-after-r1, why: "Both hold that a score means little without the reasoning effort at which it was measured." }
research:
  pack: false
  sources: [astra, fable, gemini4, kimik3, deepseekv4, glm5, epochbench, astracard, argoncard]
---

## Topics

- snapshot: What developers publish
- effort-settings: Published effort controls, 2025 to 2026
- ranking: Reading a ranking (main result)

## Left to other chapters

- evaluation: the comparison protocol and error bars
- reasoning-after-r1: how reasoning effort is trained, set and budgeted
- compute-milestones: earlier systems and what their compute explains
- kaplan-scaling: the count of six operations per weight per token
- moe: mixtures of experts, with total and active weights
