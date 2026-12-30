---
title: "Variance"
part: 0
tier: full
status: reviewed
tour: true
map-parent: expectation
question: "How do we measure typical squared spread around an average?"
essence: "Variance is the expected squared deviation from the mean."
graph-edges:
  needs: [expectation]
research:
  pack: true
  sources: [durrett-probability, grinstead-snell, blitzstein-hwang, esl, bouthillier21, charlesworth18, tiny]
---

## Topics

- history: Two laws with one mean
- second-moment: The second central moment
- covariance: Covariance and correlation
- sums: Variance of sums and averages
- correlated: Correlated and finite-population averages
- chebyshev: Chebyshev's inequality and error bars
- total: Total variance
- batch: Batch losses with shared negatives
- evidence: Correlated repetitions in benchmarks
- limits: What variance does not measure
- appendix-sample: Appendix: the sample variance
- appendix-numerics: Appendix: computing a variance in floating point

## Old plan, to trim

(packed). Define variance as a second central moment and identify the covariance terms in a sample mean. Use total variance to distinguish within-group spread from variation between conditional means. The TinyCLIP toy batch illustrates why shared negatives can invalidate the independent-row calculation. Leave the SGD noise-floor proof to `sgd`.
