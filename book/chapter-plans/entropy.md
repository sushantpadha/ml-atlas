---
title: "Entropy"
part: 0
tier: full
status: published
tour: true
map-parent: random-variables
question: "How much uncertainty does a probability distribution contain?"
essence: "The entropy of a discrete random variable is the average of the negative logarithm of the probability of its outcome. It is zero only when one outcome is certain, is largest on finitely many outcomes for the uniform law, and for two variables is the entropy of one plus the average entropy of the other once the first is known."
graph-edges:
  needs: [random-variables, expectation]
  coveredBy: [cross-entropy]
research:
  pack: true
  sources: [shannon48, shannon51, hartley28, polyanskiy-wu, mackay03, csiszar08, paninski03, bishop, murphy, tiny, tiny-supp]
---

## Topics

- introduction: Uncertainty of a law over unordered outcomes
- self-information: Self-information
- entropy: Entropy of a random variable
- extremes: Extremes and concavity
- chain-rule: Joint and conditional entropy (main result)
- conditioning: Conditioning reduces entropy on average
- teacher: The teacher target of a two-pair batch
- sequences: Entropy per symbol of a sequence
- estimation: Estimating entropy from samples
- variants: Other measures of uncertainty
- limits: Limits and open questions

## Appendix

- logarithm: Additivity forces the logarithm
- uniqueness: Shannon's axioms and counting sequences

## Left to other chapters

- variance: spread of a numerical quantity
- cross-entropy: scoring outcomes of one law with another, and code lengths
- kl: the divergence between two laws
- softmax: laws of largest entropy under further constraints
- infonce-bound: what a contrastive loss says about mutual information
- temperature: how dividing scores by a constant sharpens or flattens the probabilities
- affinity: the distillation loss against a teacher's law
- gpt: predicting text one token at a time
