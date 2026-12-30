DRAFTED

The recovered draft is in `c38d6c0`. The finish pass checked each change against that draft and the source pack. The quantile proof uses the right continuity of the CDF to include the left endpoint of its upper level set. The replacement proof conditions on the event of distinct indices and uses the union bound over pairs. The appendix conditions on the coincidence of the two indices and distinguishes independence given a fixed dataset from dependence after averaging over datasets.

The PyTorch example and exact enumeration in `checks/sampling.py` passed. They cover the inverse CDF, the batch and count laws, the collision probabilities, data construction and the random dataset example. MDX compilation, math, image paths and chapter links passed.

I checked the cited Ross passage in the eighth edition and corrected its section number. I checked Grinstead and Snell's account, LAION's filters, TinyCLIP's supplement and the pinned training code. The historical account is secondary. TinyCLIP's source allocation, actual record counts and sampling flags for the combined run remain unknown. The chapter labels the mixture arithmetic as conditional on its reading of the 2:1 ratio. The cited Blitzstein and Hwang theorems and the remaining textbook claims follow the pack. The figures have not been checked in the app at 390 px.

## Shared entries

Add these entries to `src/sources.json`.

~~~json
{
  "grinstead-snell": {"title":"Introduction to Probability","authors":"Grinstead and Snell","year":2006,"url":"https://math.dartmouth.edu/~prob/prob/prob.pdf","bestFor":"Random number generation, independent trials and Cauchy averages","opened":"2026-12-30"},
  "ross-probability": {"title":"A First Course in Probability, 8th ed.","authors":"Ross","year":2010,"url":"https://www.pearson.com/en-us/subject-catalog/p/first-course-in-probability-a/P200000006334","bestFor":"Section 10.3, discrete simulation by cumulative probabilities","opened":"2026-12-30"},
  "blitzstein-hwang": {"title":"Introduction to Probability, 2nd ed.","authors":"Blitzstein and Hwang","year":2019,"url":"https://projects.iq.harvard.edu/stat110/home","bestFor":"Ordered sampling, the hypergeometric law and the probability integral transform","opened":"2026-12-29"},
  "laion400m": {"title":"LAION-400M: Open Dataset of CLIP-Filtered 400 Million Image-Text Pairs","authors":"Schuhmann et al.","year":2021,"url":"https://arxiv.org/abs/2111.02114","bestFor":"Section 3, data collection, filtering and deduplication","opened":"2026-12-30"},
  "tinyclip-loader": {"title":"TinyCLIP training data loader","authors":"Microsoft Cream contributors","url":"https://github.com/microsoft/Cream/blob/a9e4359984d47924e588a12e5316ffccb095b98a/TinyCLIP/src/training/data.py","bestFor":"Shard resampling and buffered shuffling","opened":"2026-12-30"}
}
~~~

Add this `specific` source list in `src/graph.ts`.

~~~ts
sampling: ["grinstead-snell", "ross-probability", "blitzstein-hwang", "bishop", "ssbd", "murphy", "laion400m", "tiny", "tiny-supp", "tinyclip-loader"],
~~~

Add this entry in `src/revision.ts`.

~~~ts
sampling: {
  after: "replacement",
  question: "Every position of a batch is uniform over the records. What event distinguishes a batch drawn with replacement from a batch drawn without replacement?",
  answer: "There is a repeated index. Its probability is zero without replacement and equals one minus the product of the successive probabilities of drawing a fresh index with replacement. This difference is the total variation distance.",
  recall: [
    ["inverse", "Derive the CDF of the quantile transform applied to a uniform draw."],
    ["replacement", "Explain why the two replacement rules have uniform marginals."],
    ["construction", "Write the law of a record after source weighting and filtering."],
  ],
},
~~~

Add `"sampling": {"status":"drafted","commit":":/Finish the recovered probability chapters"}` to `docs/status.json`.
