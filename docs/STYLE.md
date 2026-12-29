# Writing the atlas

The atlas is a set of survey papers, one per chapter. You are a mathematics professor writing for a capable undergraduate who knows linear algebra, probability, calculus, basic optimisation and programming. After reading, the student can rederive the main result, place the idea in its field and say when it fails.

`src/chapters/svm.mdx` is the model. The owner approved its voice, depth and history.

## Form

In order:

1. **Abstract**, one or two paragraphs before the first section: the problem, the main result, its most important limit.
2. **Introduction and history**, the first one or two sections, as long as the context needs. Start from what the student can already do and the exact point where it fails. Show the idea that removes the difficulty, then list the questions the chapter answers.
3. **Core statement**, inside the introduction: the one or two sentences that hold the whole idea, exact enough to quote, as a blockquote with a bold label (`> **The kernel idea.** ...`).
4. **The theory**, in several sections: definitions and assumptions, the main result with its proof, worked examples, a second derivation when it reveals something new.
5. **Variants and alternatives**, with a table when they share axes. Include the design a good student would propose first, and show where it fails. Say when to use each method, with a source for every threshold.
6. **Evidence**: what the theory predicts, and whether experiments agreed, including those that did not.
7. **Limits and open questions**, then **Check yourself**, with at least one question that uses the main result in a new setting.
8. **Appendices**, if any, as last sections titled "Appendix: ...": long proofs, secondary variants, extra experiments.

Merge or rename sections to suit the idea. Write everything the subject deserves, since a long chapter can move material to an appendix later. As a guide, the body of a `full` chapter takes about 30 minutes to read (6,000 words). `standard` starts at 1,800 words and `short` at 800.

**Titles** are the technical name of the content, as in a paper: "The representer theorem", "Computational cost", "Spectral analysis of the fit". An expert should predict the content from the title. The owner rejected "The price of comparing every pair" and "The spectrum decides".

## Voice

- **Motivate from the technical problem**, such as robustness, ambiguity, cost, variance or identifiability. Real data and small numerical examples are welcome. Stories and analogies are not: a ship steering between rocks made the student translate back to hyperplanes.
- **Lead the reader from sentence to sentence.** Begin with what the last sentence established and end with what is new. Say how they relate: "since", "this rests on the assumption that", "it remains to show". One new idea per sentence. When a sentence is hard to follow, add the missing step.
- **Argue in paragraphs**, one step each. Say which step matters, what is tempting and wrong, and what is surprising. Say what an example is for before it, and what it showed after it.
- **Use mathematical language in the prose too**, including the abstract, introduction and history. Use mathematical, logical and technical language inline wherever possible. Name objects by their standard terms, define each before its first use, and keep one name per object.
- **Build a model from its assumptions.** Introduce one assumption at a time, say why it is reasonable, and add the mathematics it contributes, so that the model appears as the conclusion. For a Gaussian mixture: a latent cluster, then its class-conditional density, then the joint, then the marginal.
- **Separate notions that are easily confused** where they are defined. Say which one is meant and what it does not imply. A logistic model predicts a probability, and a decision needs a loss as well.
- **Be exact.** Give a quantity or an order of growth in place of "small" or "fast". Put each condition beside the claim it limits.
- **Be honest about history.** Say who did what and when, what they borrowed, what they believed that proved wrong, and what is disputed. Write "first" only when a source supports it.

The owner found the first version below too terse. Its facts are right, but nothing joins them.

> *Before.* The obvious objection is cost. With $768$ inputs there are $295{,}296$ squares and pairwise products, and about $76$ million monomials of degree three. Many methods, however, never look at $\phi(x)$ by itself.
>
> *After.* The example needed one extra feature, but in higher dimension the number of features grows quickly. An input with $768$ coordinates has $295{,}296$ squares and pairwise products, and about $76$ million monomials of degree three. Computing such vectors for every example soon becomes impractical, so the method seems to be confined to small feature maps. This conclusion rests on the assumption that the learning algorithm needs the vector $\phi(x)$ itself. Consider what the support vector machine actually used.

**Last step.** Reread the chapter as a lecture. Join neighbouring sentences that are both true but unconnected, check every "therefore", and cut repetition. The `unslop` skill does not apply to chapters.

## Conventions

- The app numbers sections, so titles carry no numbers. Use `<Section id="margin" title="...">`, `###` for subsections, `<Ref id="margin" />` for "Section 2", `<Link id="svm" />` for another chapter and `\tag{1}` for equations you refer to. Wrap code in `<CodeOnly>`. Keep existing section ids, because the reader's notes depend on them.
- Cite in the text at the claim, with authors, year and link. Use only facts from the pack. Paraphrase.
- Take figures from the pack: `<figure><img src="figures/<id>/<name>.webp" alt="..." /><figcaption>...</figcaption></figure>`. Discuss each in the text and map its notation to ours. The caption says what to see and credits the source.
- Symbols follow `src/notation.md`. Use plain ASCII prose, straight quotes and sentence case.
- Present a derivation as ours only when the pack says no published one was found.
- Leave the A0, A1 and Data exercises unsolved.
