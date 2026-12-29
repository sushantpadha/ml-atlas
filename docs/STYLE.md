# Writing the atlas

Write each chapter as a survey for a capable undergraduate who knows linear algebra, probability, calculus, basic optimisation and programming. After reading, the student can rederive the main result, place it in context and say when it fails. Use [SVM](../src/chapters/svm.mdx) and [cross-entropy](../src/chapters/cross-entropy.mdx) as models for voice and depth.

## Chapter structure

1. **Abstract.** In one or two paragraphs before the first section, state the problem, main result and most important limit.
2. **Introduction and history.** Start with what the reader can already do and the exact point where it fails. Introduce the idea that addresses the problem and list the questions the chapter answers. State the idea in one or two sentences in a labelled blockquote, such as `> **The kernel idea.** ...`.
3. **Theory.** Build the model one assumption at a time. Explain why each assumption enters, define the objects, prove the main result and work through an example. Add a second derivation when it explains something new.
4. **Alternatives and evidence.** Include the first design a student would try and show where it fails. Use a table when methods share comparison criteria. Give the conditions for choosing each method and cite every numerical threshold. Compare the theory's predictions with experiments, including results that disagree.
5. **Limits and open questions.** Follow with **Check yourself** and ask at least one question that applies the main result in a new setting.
6. **Appendices.** Put long proofs, secondary variants and extra experiments last. Use titles beginning with `Appendix: `.

Merge or rename sections to suit the topic. Aim for about 6,000 words in the body of a `full` chapter. A `standard` chapter starts at 1,800 words and a `short` chapter at 800. Use technical section titles such as "The representer theorem" and "Computational cost".

## Prose

- Use mathematical, logical and technical language inline wherever possible, including in the abstract, introduction and history. Define standard terms before first use and use one name per object.
- Build each paragraph around one step of the argument. Start each sentence from what the previous sentence established and make the logical connection explicit. Put conditions beside the claims they limit. Use quantities or orders of growth where available.
- Motivate with the technical problem and use real data or small numerical examples to illustrate it. State what each example tests before working it out, then explain what the result shows.
- Name who did what, when and what they borrowed. Report changes of view and disputes where the pack documents them. Claim priority only when a source supports it.
- Reread the chapter as a lecture. Check that each conclusion follows, fill missing steps and cut repeated claims.

## Sources and MDX

- Use the chapter's source pack. Paraphrase and cite authors, year and link at the claim. Credit a derivation as ours only when the pack records that it found no published version.
- Use figures from the pack. Include alt text, explain how the figure's notation maps to ours, and credit the source in the caption.
- Keep existing section IDs because reader notes depend on them. Use unnumbered `<Section id="margin" title="...">` headings and `###` subsections. Use `<Ref id="margin" />` for section references, `<Link id="svm" />` for chapter links and `\tag{1}` for equations cited in the text. Wrap code in `<CodeOnly>`.
- Follow [notation](../src/notation.md). Use ASCII prose, straight quotes and sentence case. Leave the A0, A1 and Data exercises unsolved.
