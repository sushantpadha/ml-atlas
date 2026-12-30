DRAFTED

The finish pass checked the log additivity argument, the extremal bounds and equality cases, the chain rule for countable laws, conditioning, concavity and the stationary entropy rate. The proof now states where finiteness is needed to subtract entropies or conclude independence. The plug-in result applies to a fixed count of i.i.d. samples. The OR example's joint table now gives one bit of conditional entropy at V=0 and zero at V=1.

The PyTorch example and the calculations in `checks/entropy.py` passed. They cover the grouping and conditioning examples, teacher entropy and the expected loss, and exact Bernoulli plug-in bias. MDX compilation, math, image paths and chapter links passed.

I checked Shannon's 1951 estimates, Paninski's Figure 1 and Proposition 8, and Polyanskiy and Wu's method-of-types bound. The chapter treats Shannon's human-guess bounds as estimates subject to sampling error. Historical claims about statistical mechanics and Hartley rely on the pack's sources. Figure reuse permissions and the 390 px app layout remain unverified.

## Shared entries

Add these entries to `src/sources.json`.

~~~json
{
  "shannon51": {"title":"Prediction and Entropy of Printed English","authors":"Shannon","year":1951,"url":"https://sites.socsci.uci.edu/~rfutrell/teaching/itl-davis/readings/shannon1951prediction.pdf","bestFor":"Frequency estimates and guessing-based bounds on English entropy","opened":"2026-12-30"},
  "hartley28": {"title":"Transmission of Information","authors":"Hartley","year":1928,"url":"https://monoskop.org/images/a/a6/Hartley_Ralph_VL_1928_Transmission_of_Information.pdf","bestFor":"Logarithmic information for equally likely sequences","opened":"2026-12-29"},
  "polyanskiy-wu": {"title":"Information Theory: From Coding to Learning","authors":"Polyanskiy and Wu","year":2025,"url":"https://people.lids.mit.edu/yp/homepage/data/itbook-export.pdf","bestFor":"Discrete entropy, method of types and conditioning","opened":"2026-12-30"},
  "mackay03": {"title":"Information Theory, Inference, and Learning Algorithms","authors":"MacKay","year":2003,"url":"https://www.inference.org.uk/itprnn/book.pdf","bestFor":"Equation 2.34, self-information","opened":"2026-12-29"},
  "csiszar08": {"title":"Axiomatic Characterizations of Information Measures","authors":"Csiszar","year":2008,"url":"https://doi.org/10.3390/e10030261","bestFor":"The history of entropy and alternative axiom systems","opened":"2026-12-29"},
  "paninski03": {"title":"Estimation of Entropy and Mutual Information","authors":"Paninski","year":2003,"url":"https://www.stat.columbia.edu/~liam/research/pubs/info_est-nc.pdf","bestFor":"Plug-in bias, Miller-Madow correction and fixed-sample impossibility of unbiased entropy estimation","opened":"2026-12-30"}
}
~~~

Add this `specific` source list in `src/graph.ts`.

~~~ts
entropy: ["shannon48", "shannon51", "hartley28", "polyanskiy-wu", "mackay03", "csiszar08", "paninski03", "bishop", "murphy", "tiny", "tiny-supp"],
~~~

Add this entry in `src/revision.ts`.

~~~ts
entropy: {
  after: "teacher",
  question: "Can observing that both pairs share a concept raise the entropy of the teacher's caption label?",
  answer: "Yes. In that condition the teacher row is uniform and its entropy exceeds the marginal label entropy. Conditional entropy averages over both conditions, and that average is lower than the marginal entropy.",
  recall: [
    ["extremes", "Prove the finite-alphabet entropy bound and identify the equality case."],
    ["chain-rule", "Derive conditional entropy from the factorisation of a joint law."],
    ["conditioning", "Give a case where one observation raises entropy although the average falls."],
  ],
},
~~~

Add `"entropy": {"status":"drafted","commit":":/Finish the recovered probability chapters"}` to `docs/status.json`.
