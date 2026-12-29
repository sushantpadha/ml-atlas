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
- Build each paragraph around one step of the argument. Start each sentence from what the previous sentence established and make the logical connection explicit ("since", "this assumes", "it remains to show"). Put conditions beside the claims they limit. Give symbols, shapes and orders of growth in place of "large" or "slow".
- Motivate from the technical problem: robustness, ambiguity, cost, variance or identifiability. Replace invented stories and analogies (a harbour office, a water pipe) with that problem and keep the data under plain names. Real inputs such as "Dog bites man" stay.
- Carry one small example through the chapter and change it to motivate the next idea, as [SVM](../src/chapters/svm.mdx) adds a seventh point to six. State what each use of it tests and what it showed.
- Before a proof, say what remains to be shown. After a result or experiment, say what it does not establish. End a section on the limit the next one addresses.
- Name who did what, when and what they borrowed. Report changes of view and disputes where the pack documents them. Claim priority only when a source supports it.
- Reread the chapter as a lecture. Check that each conclusion follows, fill missing steps and cut repeated claims.

The owner approved the second version below.

> *Before.* Look at what one step does. The arithmetic is small, since there is a single new row. The reading is large, since every cached number has to travel from memory to the chip.
>
> *After.* At decoding step $t \le d$, a layer of width $d$ performs on the order of $bd^2$ multiplications for a batch of $b$ sequences. It reads on the order of $btd$ cached numbers and $d^2$ weights, so it reads about $t/d + 1/b$ numbers per multiplication. An accelerator completes many multiplications in the time it takes to read one number from memory. When $t$ approaches $d$, memory bandwidth therefore sets the duration of the step.

## Sources and MDX

- Use the chapter's source pack. Paraphrase and cite authors, year and link at the claim. Credit a derivation as ours only when the pack records that it found no published version.
- Use figures from the pack. Include alt text, explain how the figure's notation maps to ours, and credit the source in the caption.
- Keep existing section IDs because reader notes depend on them. Use unnumbered `<Section id="margin" title="...">` headings and `###` subsections. Use `<Ref id="margin" />` for section references, `<Link id="svm" />` for chapter links and `\tag{1}` for equations cited in the text. Wrap code in `<CodeOnly>`.
- Follow [notation](../src/notation.md). Use ASCII prose, straight quotes and sentence case. Leave the A0, A1 and Data exercises unsolved.
