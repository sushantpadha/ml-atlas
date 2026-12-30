---
title: "DPO"
part: 7
tier: standard
status: published
map-parent: rlhf
question: "Can preference pairs train a policy without fitting a separate reward model?"
essence: "The best policy under a KL-penalised reward determines that reward up to a constant for each prompt, so DPO reads a policy's scaled log ratio to the reference as a reward and fits it to preference pairs, with no sampling, separate reward model or critic. The loss constrains only the gap between the two responses, so both can become less likely while it falls."
graph-edges:
  needs: [rlhf]
  coveredBy: [rlhf]
  sameIdea:
    - { to: reward-models, why: "The same comparison loss, with the policy's log ratio as the score." }
    - { to: logistic, why: "Both fit a yes or no label through a sigmoid. Here its input is the gap between the policy's log ratios for the two responses." }
  tradesOff:
    - { to: rlhf, why: "Optimising preference pairs directly removes the separate reward model and PPO loop at the cost of relying on offline preference data.", source: dpo }
research:
  pack: false
  sources: [dpo, displacement]
---

## Topics

- detour: From preferences to a policy without a reward model
- backwards: The reward implied by a policy (main result)
- down: Likelihood displacement and fixed data

## Left to other chapters

- rlhf: the KL-penalised objective and its optimum
- reward-models: the Bradley-Terry model and what comparisons fix
- ppo: the reinforcement learning update that DPO removes
- logistic: the sigmoid and the log loss
