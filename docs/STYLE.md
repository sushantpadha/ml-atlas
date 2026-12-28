# Voice

This section wins over every other rule in this file and in SPEC.md where they conflict. Existing chapters predate it, so do not copy their tone.

Write in the `professor` style of `~/.agents/skills/big-learn/references/styles.md`. Read that section before drafting. For the tone in use, read the prose of `/mnt/linuxdata/projects/godemperor-versions/v5/.scratch/report/report.md`, and ignore its report layout.

- **Write for a technical reader.** Assume undergraduate mathematics and introductory ML. Use the field's terms and basic abstractions, such as map, distribution, expectation, operator, subspace, invariance, estimator and complexity. Define a term once, exactly, then use it.
- **State things formally.** Introduce the objects with their types and shapes, state the claim, give its assumptions, then derive it. Use a displayed equation wherever it says more than a sentence. Set apart definitions and propositions as a textbook would.
- **Carry the argument in full paragraphs.** Each paragraph is one step. Join a premise and its consequence in one sentence when they are one inference. This replaces rule 28 below. Runs of short, simple sentences read as bland, so avoid them.
- **Keep the detail.** Include the mechanism, the conditions, the numbers, the failure cases and what the evidence does not show. Chapter tiers set scope, and length follows from the argument. A `short` chapter may run to two pages.
- **Use an everyday analogy only when it maps to the mathematics.** Do not open a technical chapter with a story when the technical problem is itself clear.

The rules against filler, hype and AI patterns below still hold.

For example, `mqa` said: "The arithmetic is small, since there is a single new row. The reading is large, since every cached number has to travel from memory to the chip. So the chip sits idle and waits for old keys." The target is:

> At decoding step $t \le d$, a layer of width $d$ performs on the order of $bd^2$ multiplications for a batch of $b$ sequences. It reads on the order of $btd$ cached numbers and $d^2$ weights, so it reads about $t/d + 1/b$ numbers per multiplication. An accelerator completes many multiplications in the time it takes to read one number from memory. When $t$ approaches $d$, memory bandwidth therefore sets the duration of the step, and the arithmetic units wait for the cache.

## Final edit

Edit every chapter once after its argument is complete, as a separate pass over the whole text. Do both steps in order:

1. **Unslop.** Apply `~/.agents/skills/unslop/SKILL.md`, except where the Voice section differs. Cut filler, figurative verbs and personified hardware.
2. **Technical writing.** Read each sentence as a specialist would. Replace a vague word such as "small", "fast" or "a lot" with a quantity, an order of growth or a comparison. Name the actor, the object and the condition under which the claim holds. Use one term per concept, define each symbol before its first use, and check that every "so" and "therefore" follows from what precedes it.

This edit must not add a claim without a source or a derivation, and must not remove a condition.

# Figures

Prefer a proper diagram from the original source to a simplified redrawing. Extract it from a paper, book, official blog, talk or lecture video when it shows the architecture, mechanism or result better than we can. Draw our own SVG for computed examples and for ideas no source draws well.

- Save files as `public/figures/<chapter-id>/<name>.webp`, or `.svg` for a vector original. Crop to the figure, keep its labels legible at 390 px, and stay under 300 KB, because the offline cache downloads every file.
- Use `<figure><img src="figures/<chapter-id>/<name>.webp" alt="..." /><figcaption>...</figcaption></figure>`. Describe the content in `alt`. The stylesheet puts a white background behind images so that they read in the dark theme.
- In the caption, say what to look at, then credit the authors, the title and the figure, page or timestamp, with an `<a href="...">` to the original. Add the source to `src/sources.json` and to the chapter in `src/graph.ts`. Record the original URL and its licence, or "licence not stated", in `docs/reviews/<id>.md`.
- Explain every copied figure in the text. Map its notation to ours.
- Never generate an imitation of a source figure or credit a redrawn figure as the original.

# Sources

Cite official sources first: the original paper, the authors' code, a vendor's own documentation, or a lab's technical report. Textbooks come next, then well-known explainers. Work on the important chapters first, meaning the `full` tier and the tour.

Books are in `/mnt/data/vault/books/`. Treat the folder as read-only. The most relevant are `bishop.pdf`, `pml-book.pdf`, `ISLP_website.pdf`, `understanding-machine-learning-theory-algorithms.pdf`, `bv_cvxbook.pdf` and `CAQA-6e_hennessy-patterson-computer-architecture-2017.pdf`.

Save downloaded papers, pages and video frames in `/home/dietcoke/.t3/projects/ml2/.sources/<source-id>/`. Git ignores it. Use that absolute path from every worktree. Read the PDF itself for equations, tables and figures, because a web fetch summary can misquote them. Download only what is openly available.

# Teaching

Ask what failed before introducing a method. Draw one picture, work a tiny example, then derive the equation with shapes. Follow with pseudocode and runnable code. End with a prediction the reader can defend at a whiteboard. Use src/notation.md throughout.

Draw our own diagrams in ink with direct labels. Reserve teal for the route. Plot computed values. Credit the source of the idea.

The book allows analogies when each part maps to the math and the text says where it breaks. Use mathematical symbols in equations and figures. Keep prose ASCII. Use technical words in their precise sense. No puns or hype.

## Installed writing rules

3. No trailing "-ing" phrases that add no fact ("highlighting...", "ensuring...").
5. No vague attributions ("experts believe"). Name the source or delete.
7. No AI vocabulary: additionally, crucial, delve, enhance, foster, landscape, pivotal, showcase, testament, underscore, vibrant.
8. Say "is" or "has", not "serves as", "stands as", "boasts", "features".
9. No "not just X, but Y". State the point.
10. Don't force ideas into threes.
11. One name per thing. Repeat it.
12. No "from X to Y" unless X and Y sit on a real scale.
13. No em dashes, en dashes, or hyphens used as dashes, and no parentheses in their place. Use a period or a comma.
14. A colon goes before a list or an example, never mid-sentence as a connector.
15. Don't bold every proper noun or acronym.
16. No bold label and colon that restates its line ("**Performance:** Performance improved..."). A bold lead-in that ends in a period and adds new detail is fine.
17. Sentence case headings.
18. No decorative emojis.
19. Straight quotes.
20. No chatbot phrases ("I hope this helps!", "Let me know if...").
22. No praise or agreement openers. Respond directly.
23. Cut filler. "In order to" becomes "to". Delete "it is important to note that".
24. One hedge at most: "may".
25. No generic conclusions. State specific plans or facts.
26. No abstract metaphor nouns: substrate, wedge, vector, nexus, primitive, harness, surface, scaffolding, paradigm, ratchet, north star, flywheel. Use the concrete word.
27. Say what it does, not how it feels. Name the mechanism or the number. Cut a sentence that could appear unchanged in another project's docs.
28. Replaced by the Voice section. Still split a sentence the reader has to reread.
29. Active voice. Name the actor unless it is unknown or doesn't matter.
30. Cut adverbs or use a stronger verb. Give the number.
31. Use the plain word: "use", not "utilize" or "leverage".
32. No metaphor, aphorism, personified code, or figurative verb where a literal phrase exists.
33. Write whole sentences with their articles and verbs. Spell out arrows and abbreviations.

## Human documentation overrides

Read `~/.agents/skills/unslop/SKILL.md` and apply every rule, with two changes:

- Rule 24: state the behavior directly, and gather real caveats in one short section at the end. Keep real uncertainty.
- Rule 33: arrows (`->`) are fine inside code, tables and diagrams.

Then follow these rules:

1. Write full sentences. Use "we" for design choices, "it" or the component's name for behavior, and "you" for instructions. Introduce a list with a sentence. Say why when a choice isn't obvious. Tables, code and layout trees can stay terse.
2. Give concrete specifics: a number, a command, a filename or a version. Cut a claim you can't make concrete.
3. Start with the real information and end on the last real point.
4. Match the format the reader expects, such as a README layout or a docstring convention. Infer it from the surrounding files, or ask.
5. Use plain ASCII. Check with `grep -nP '[^\x00-\x7F]' FILE`.
6. Write it ready to ship, with no further editing pass.

## First reader pass

Put the prediction above the control. State which inputs you chose and which quantities the figure computes. Give the reader one test they can run on a broken model. Use a subscript in the chapter heading when the plain graph title contains a variable.

Start each control at the value used in the worked example beside it.

For a running state, show one update where the reference changes and one where it stays fixed. Use a constant coordinate to test a weighted average.

## Slice review

Derive the quantity the reader cares about. Attention uses score gaps, so explain the gap even after deriving a single score's variance. Expose changing numbers to screen readers. Keep the phone reading action above the description. Test keyboard focus and touch alongside hover.

Show what a loss charges for one choice before averaging it over a batch. Explain which denominator changes when you switch direction.

Use two tests for axis mistakes. Choose unequal sizes to catch shape mismatches and change a single entry to see which outputs move.

Place fixed labels at their own endpoints and keep numeric readouts on a separate baseline when two marks can cross.

Name both the fixed query and the candidates it ranks. A row fixes an image and ranks captions. A column fixes a caption and ranks images.

## Revision passes

Ask for a prediction about a changed input before the next explanation. Keep the answer hidden. Link each revision bullet back to the section that reconstructs the idea.

Keep the reference point fixed when testing a local approximation. Label the difference between a predicted change and the final loss.
