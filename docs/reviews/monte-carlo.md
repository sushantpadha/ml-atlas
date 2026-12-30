DRAFTED

The finish pass checked the saved draft against the pack. Linearity gives unbiasedness, independent draws give the variance formula and the i.i.d. central limit theorem gives asymptotic interval coverage with positive finite variance. The two-row example uses the same sum of squared deviations twice and changes the sample variance denominator from n-1 to 2n-1. The eight-row example sums pairwise covariance in the variance of a batch mean.

The checks in `checks/monte-carlo.py` passed. They enumerate the exact binomial coverages, the eight-row loss distribution and the rare-loss example. They also verify the reported interval widths and loss bound. MDX compilation, math, image paths and chapter links passed.

Table 1 of TinyCLIP reports 61.4% for the ViT-45M/32 and 62.9% for the LAION-400M OpenCLIP baseline. Section 4.1 identifies a LAION-2B model as the distillation teacher. The ImageNet interval assumes independent images, a fixed evaluation procedure and the standard 50,000-image split. These assumptions were not verified for TinyCLIP. Actual row dependence and whether the published runs match the default temperature setting remain unknown. The early history follows Owen's secondary account. The plot layout has not been checked in the app at 390 px.

## Shared entries

The spine calls for a short treatment. Keep the graph tier `full` for now because `checks/graph.ts` requires every on-route chapter to have that tier. The main chapter leaves the ImageNet calculation and rare-loss example in appendices.

Add this entry to `src/sources.json`.

~~~json
{
  "owen-mc": {"title":"Monte Carlo Theory, Methods and Examples","authors":"Owen","year":2013,"url":"https://artowen.su.domains/mc/","bestFor":"Chapters 2 and 8, standard errors, tail limitations and dependent pairs","opened":"2026-12-30"}
}
~~~

Add this `specific` source list in `src/graph.ts`.

~~~ts
"monte-carlo": ["owen-mc", "grinstead-snell", "tiny", "tiny-supp", "recht"],
~~~

Add this entry in `src/revision.ts`.

~~~ts
"monte-carlo": {
  after: "dependence",
  question: "Every loss is stored twice. What changes when you use all rows to compute a mean and its standard error?",
  answer: "The mean is the same. Counting copies as independent underestimates the standard error by a factor approaching the square root of two.",
  recall: [
    ["standard-error", "Derive the variance of the mean of independent draws and state the assumptions of the normal interval."],
    ["dependence", "Identify the independent units in the toy contrastive loss."],
    ["tails", "Explain how a finite-variance loss can give a zero estimated standard error."],
  ],
},
~~~

Add `"monte-carlo": {"status":"drafted","commit":":/Finish the recovered probability chapters"}` to `docs/status.json`.
