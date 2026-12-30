---
title: "Monte Carlo estimates"
part: 0
tier: full
status: reviewed
tour: true
map-parent: sampling
question: "How can sampled values estimate an intractable expectation?"
essence: "Average a function over independent draws. The standard error falls roughly as one over the square root of sample count."
graph-edges:
  needs: [sampling, expectation, variance]
research:
  pack: true
  sources: [owen-mc, grinstead-snell, tiny, tiny-supp, recht]
---

## Topics

- estimation: Sample-mean estimation
- standard-error: Standard error and normal intervals
- dependence: Dependent draws in batch losses
- limits: Limits and open questions
- accuracy: Appendix: Sampling error for zero-shot accuracy
- tails: Appendix: Heavy tails and rare large losses

## Old plan, to trim

(packed, short page). Estimate an expectation with a sample mean and explain when the standard error decays as the inverse square root of the number of draws. Use independent TinyCLIP toy batches to show why estimating uncertainty over dependent rows undercovers. Leave the gradient estimators to `policy-gradients` and `sgd`.
