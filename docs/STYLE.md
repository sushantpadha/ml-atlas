# Writing the atlas

Each chapter is a survey paper written by a mathematics professor for a capable undergraduate. The student knows linear algebra, probability, calculus, basic optimisation, programming and introductory ML, and enjoys mathematical papers. GPU chapters also assume a systems background and introductory CUDA.

After reading, the student can:

- say what problem forced the idea to exist and what people did before it
- rederive the main result and state its conditions
- recognise the same idea under another name
- estimate its shapes, parameters, memory and operations
- predict what breaks when an assumption or a component is removed

The models are [SVM](../src/chapters/svm.mdx) for voice, depth and history, and [cross-entropy](../src/chapters/cross-entropy.mdx) for structure, flow and section titles. This file is the only writing guide for chapters. Leave `unslop`, `big-human-docs` and other general writing skills out, because their short, plain sentences break up a mathematical argument.

## Structure

1. **Abstract.** One or two paragraphs before the first section give the problem, the main result and its most important limit.
2. **Introduction and history.** These fill the first one or two sections and run as long as the context needs. Start from what the student can already do and the exact point where it fails. Show the idea that removes the difficulty and how people reached it, then list the questions the chapter answers.
3. **Core statement.** Inside the introduction, state the essence of the idea in one or two sentences exact enough to quote. Set them in a blockquote with a bold label, as in `> **The log loss.** ...`.
4. **Theory.** Over several sections, give definitions and assumptions, the main result with its proof, and worked examples. Add a second derivation when it explains something new.
5. **Alternatives.** Include the design a good student would propose first and show where it fails. Say when to use each method. Use a table when methods share criteria.
6. **Evidence.** Say what the theory predicts and whether experiments agreed, including those that did not.
7. **Limits and open questions**, then **Check yourself**, with hidden answers and at least one question that applies the main result in a new setting.
8. **Appendices.** Long proofs, secondary variants and extra experiments go last, under titles that begin `Appendix: `.

The idea decides the form. Merge, rename or omit parts that it does not need. A light idea may take one observation, its derivation, the result and its limits.

**Titles** name the technical content, so that an expert can predict the section from its title. Write "The representer theorem" or "Computational cost". The owner rejected "The price of comparing every pair" and "The spectrum decides".

## Depth and length

- **`full`**: about 6,000 words of body, which is 30 minutes of reading.
- **`standard`**: from 1,800 words.
- **`short`**: from 800 words.
- **Satellite** in `docs/SPINE.md`, any tier: 800 to 1,800 words on what is specific to it, with a link to its anchor for the shared argument and proof.

Add length only through content, such as a mechanism, derivation, experiment or piece of history. When a body runs long, move material to an appendix, or propose a separate chapter for a part that answers a different question. Cut scope before density or rigour.

Each fact has one home. When another chapter owns a result, state what is needed here and link to it. Say what carries over from the linked idea and what differs.

## Voice and argument

- **Speak mathematics throughout.** Use mathematical, logical and technical language inline wherever possible, including in the abstract, introduction and history. Use the field's standard terms, define each before its first use, and keep one name per object.
- **Motivate from the technical problem**, such as robustness, ambiguity, cost, variance or identifiability. An invented scene, such as a ship steering between rocks, makes the student translate back to hyperplanes. Replace it with the problem itself and give data plain names. Real inputs such as "Dog bites man" stay.
- **Go from intuition to exact form.** Say in words what a step is for and why it should work, then make it exact with a derivation, worked example or pseudocode.
- **Lead from sentence to sentence.** Begin with what the last sentence established and end with what is new. Name the relation, as in "since", "this assumes" or "it remains to show". Join a premise and its consequence when they are one inference. Let long sentences carry reasoning and short ones carry results. When a sentence is hard to follow, supply the missing step.
- **Argue in full paragraphs**, one step of the argument each. Give the reason for a choice before the choice or with it. Say what is tempting and wrong, and what is surprising. Set apart only definitions, theorems, proofs, displays, tables, figures, code and short lists.
- **Quantify.** Give a symbol, shape, number or order of growth in place of "large" or "slow". Where a sentence only asserts, add the mechanism, condition or source.
- **Close each step.** Before a proof, say what remains to be shown. After a result or experiment, say what it does not establish. End a section on the limit that the next one addresses.
- **Let the ideas carry the interest.** Leave out hype, puns and cute asides.

## Mathematics and examples

- Introduce each object with its type and shape. State the claim with its assumptions, then derive it. Put each condition beside the step or claim it limits.
- Build a model one assumption at a time. Say why each is reasonable and what mathematics it adds, so that the model arrives as the conclusion. A Gaussian mixture starts from a latent cluster, then takes its class-conditional density, the joint and the marginal.
- Separate notions that are easily confused where they are defined. A logistic model predicts a probability, and a decision also needs a loss.
- Carry one small numerical example through the chapter and change it to motivate the next idea, as SVM adds a seventh point to six. Say what each use tests before it and what it showed after it. When generalising, say what varied and what the argument really used.
- Write code in PyTorch, and GPU code in CUDA C++ or Triton. Say on the page when GPU code has not been run.

## History

Say who noticed what, when, what came before and what the work added. Separate what a famous paper introduced from what it borrowed, combined or scaled. Report what its authors believed that proved wrong and what is still disputed. Write "first" only when a source supports it.

## Sources and accuracy

- Write from the chapter's pack in `.sources/packs/`. When it lacks a fact, prefer the original paper, official code or documentation, then textbooks, then respected explainers. Open a source before citing it.
- Paraphrase, and cite authors, year and link at the claim, with a section or page where possible. Every number, date, benchmark and recommended threshold has a citation or comes from `checks/<id>.py`.
- Say where experts disagree and where a claim is uncertain. For current models, date each claim and separate what the lab published from what outsiders inferred.
- Call a derivation ours only when the pack records that no published version was found.

## Figures

- Use the original diagram when it shows an architecture, mechanism or result better than ours would. A `full` chapter has at least one, unless no source has a suitable one. Draw our own for computed examples and for ideas no source draws well.
- Give each figure one idea and discuss it in the text. Map its notation to ours. The caption says what to see and credits the authors, figure number and link. Write alt text that describes the content.
- Plot computed data in every chart. Make a figure interactive only when moving something teaches the idea.
- In inline SVG use `var(--ink)`, `var(--line)` and `var(--link)`. Teal, `var(--accent)`, belongs to the TinyCLIP tour.

## MDX

- Write `<Section id="margin" title="...">` for sections and `###` for subsections. The app adds the numbers. Keep existing section ids, because the reader's notes depend on them.
- Write `<Ref id="margin" />` for a section, `<Link id="svm" />` for a chapter and `\tag{1}` for an equation the text cites.
- Write source figures as `<figure><img src="figures/<id>/<name>.webp" alt="..." /><figcaption>...</figcaption></figure>`.
- Wrap code in `<CodeOnly>`. Fence pseudocode with `~~~text`, under 20 lines, and samples with `~~~python`, copied verbatim from `checks/<id>.py`.
- Put each answer in `<details>` with the question in `<summary>`. A `standard` chapter needs at least one and a `full` chapter three.
- Follow the symbols in [notation](../src/notation.md). Use ASCII prose, straight quotes and sentence case.
- Keep existing prediction prompts. Leave the A0, A1 and Data exercises unsolved.

## Two corrections

**Vague statements become quantities with conditions.** The owner approved the second version.

> *Before.* The arithmetic is small, since there is a single new row. The reading is large, since every cached number has to travel from memory to the chip.
>
> *After.* At decoding step $t \le d$, a layer of width $d$ performs on the order of $bd^2$ multiplications for a batch of $b$ sequences. It reads on the order of $btd$ cached numbers and $d^2$ weights, so it reads about $t/d + 1/b$ numbers per multiplication. An accelerator completes many multiplications in the time it takes to read one number from memory. When $t$ approaches $d$, memory bandwidth therefore sets the duration of the step.

**Dense, unconnected facts become an argument.** The owner found the first version too terse to follow.

> *Before.* The obvious objection is cost. With $768$ inputs there are $295{,}296$ squares and pairwise products. Many methods, however, never look at $\phi(x)$ by itself.
>
> *After.* In higher dimension the number of features grows quickly. An input with $768$ coordinates has $295{,}296$ squares and pairwise products. Computing such vectors for every example soon becomes impractical, so the method seems confined to small feature maps. This conclusion rests on the assumption that the learning algorithm needs the vector $\phi(x)$ itself.

## Last step

Reread the chapter as a lecture, without its headings and bold text. It is finished when every step follows from something the student has, every "therefore" holds, no claim is repeated, and the student could explain the idea at a whiteboard, starting from why anyone needed it.
