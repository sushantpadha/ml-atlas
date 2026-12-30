---
title: "RL on verifiable rewards"
part: 7
tier: standard
status: published
map-parent: policy-gradients
question: "When can an objective checker replace human preference labels?"
essence: "RL on verifiable rewards trains a model with a policy gradient whose reward a program computes, such as an answer match or unit tests. With a right-or-wrong reward and the group mean as baseline, the reward moves the policy only for prompts whose samples include both right and wrong answers, and the policy can satisfy a faulty check without solving the problem."
graph-edges:
  needs: [policy-gradients]
  coveredBy: [grpo]
  sameIdea:
    - { to: em, why: "Both guess something hidden, here the working behind a known answer, and refit the model to the guesses that fit. A baseline also pushes the other guesses down." }
    - { to: reward-models, why: "A program takes the place of the learned score." }
    - { to: verifiers, why: "Both judge finished solutions apart from the model that wrote them. A verifier uses the score to choose an answer, and RLVR uses an exact one to train." }
research:
  pack: false
  sources: [tulu3, r1, monitoring, dapo, yue-rlvr]
---

## Topics

- machine: Rewards computed by a program
- mixed: The probability of a mixed group (main result)
- holes: Errors of the checker
- scope: What a rising reward establishes

## Left to other chapters

- policy-gradients: the estimator and its baselines
- grpo: group advantages and the biases of their normalisation
- rlhf: learned rewards and their overoptimisation
- verifiers: checking candidates at answer time
- process-rewards: scoring single steps
- r1-generation: DeepSeek's use of rule-checked rewards
