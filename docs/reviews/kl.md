DRAFTED

`kl` is a satellite of `cross-entropy`. It links there for the decomposition, nonnegativity and the two directions of the divergence, and owns the chain rule in general, data processing, convexity, Pinsker's inequality, the Gaussian formula and the local quadratic. No pack exists for it; it was written from the `cross-entropy` pack, the neighbouring chapters and the sources below. No separate style review was run.

The finish pass checked the term-by-term step in the chain rule (including zeros of `q`), the two factorisations behind data processing and its equality condition, convexity from the labelled mixture, the derivative in the binary Pinsker bound, the reverse bound `2 TV^2 / q_min`, formula (4) and the expansion (5). `checks/kl.py` passed, including the page's PyTorch sample run on its own. It covers the running example, both triangle counterexamples (one order and the sum), the random-law tests of (2), data processing, convexity and both total variation bounds, the Gaussian values against `torch.distributions`, the local quadratic and the variational bound in the first question.

Opened: Polyanskiy and Wu (definition 2.1, example 2.2, theorems 2.15 to 2.17, 5.1 and 7.10) and Kingma and Welling, appendix B. Kullback and Leibler (1951) could not be downloaded from Project Euclid; the attribution is through Bishop, as in the `cross-entropy` pack. The page has no figure. The app build, `npm run check` and the 390 px layout were not run; the chapter check needs the `src/graph.ts` source list below.

## Shared entries

`src/sources.json`: add these, unless the `entropy` review already added `polyanskiy-wu`.

~~~json
{
  "polyanskiy-wu": {"title":"Information Theory: From Coding to Learning","authors":"Polyanskiy and Wu","year":2025,"url":"https://people.lids.mit.edu/yp/homepage/data/itbook-export.pdf","bestFor":"Divergence: chain rule, data processing, convexity and Pinsker","opened":"2026-12-30"},
  "kingma-welling": {"title":"Auto-Encoding Variational Bayes","authors":"Kingma and Welling","year":2013,"url":"https://arxiv.org/pdf/1312.6114","bestFor":"Appendix B, the Gaussian KL penalty","opened":"2026-12-30"}
}
~~~

`src/graph.ts`, `specific` source list:

~~~ts
kl: ["polyanskiy-wu", "bishop", "kingma-welling"],
~~~

`src/revision.ts`:

~~~ts
kl: {
  after: "processing",
  question: "Two classes of a teacher and a student are merged into one. When does the divergence between them stay the same?",
  answer: "When the two have the same conditional distribution within the merged pair, among cases where the teacher reaches it. Otherwise it falls, given that it was finite.",
  recall: [
    ["chain", "State the chain rule and say which law averages the conditional term."],
    ["processing", "Derive data processing by factoring one joint law in two orders."],
    ["pinsker", "Reduce Pinsker's inequality to two outcomes and say why the converse fails."],
  ],
},
~~~

`docs/status.json`: `"kl": {"status":"drafted","commit":":/Draft the KL divergence chapter"}`.

`src/bibliography.json`: regenerate with `npm run bib` after the sources are added.
