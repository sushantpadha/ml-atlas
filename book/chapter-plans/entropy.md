---
title: "Entropy"
part: 0
tier: full
status: reviewed
tour: true
map-parent: random-variables
question: "How much uncertainty does a probability distribution contain?"
essence: "Entropy is the expected negative log probability of an outcome."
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
- chain-rule: Joint and conditional entropy
- conditioning: Conditioning reduces entropy on average
- teacher: The teacher target of a two-pair batch
- sequences: Entropy per symbol of a sequence
- estimation: Estimating entropy from samples
- variants: Other measures of uncertainty
- limits: Limits and open questions
- logarithm: Appendix: Additivity forces the logarithm
- uniqueness: Appendix: Shannon's axioms and counting sequences

## Old plan, to trim

(packed). Derive expected self-information, its uniform maximum, and conditional entropy. Use the TinyCLIP toy batch to distinguish an average reduction in entropy from a reduction in every condition. Leave forecast scoring and model projection to `cross-entropy`.
