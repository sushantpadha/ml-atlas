---
title: "DPO"
part: 7
tier: standard
status: reviewed
map-parent: rlhf
question: "Can preference pairs train a policy without fitting a separate reward model?"
essence: "DPO optimises a preference objective using policy and reference log probabilities directly."
graph-edges:
  needs: [rlhf]
  coveredBy: [rlhf]
  sameIdea:
    - { to: reward-models, why: "The same comparison loss, with the policy's log ratio as the score." }
    - { to: logistic, why: "A yes or no label on a difference, where the features are log probabilities." }
  tradesOff:
    - { to: rlhf, why: "Optimising preference pairs directly removes the separate reward model and PPO loop at the cost of relying on offline preference data.", source: dpo }
research:
  pack: false
  sources: [dpo, displacement]
---

## Topics

- detour: From preferences to a policy without a reward model
- backwards: The reward implied by a policy
- down: Likelihood displacement and fixed data

## Old plan, to trim

Derive paired log odds relative to a reference. Contrast the explicit RLHF reward model.
