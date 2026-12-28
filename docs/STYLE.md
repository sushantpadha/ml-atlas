# Writing the atlas

**Goal.** A technical reader finishes a chapter able to say why the idea had to exist, rederive its main result, and tell when it fails. Everything below serves that.

## Let the idea decide the form

Go from the top down. First give the motivation: what we want, and what stands in the way. Then give the intuition: the observation that removes the obstacle, and why it works. Then make it exact.

Include a part only when this idea needs it. Two chapters of the same tier may look nothing alike.

- **A light idea** can be one observation. "This computation gets cheaper once you notice that the sum factors." The derivation follows, then the result, its conditions and its limits, and the chapter ends.
- **A heavy idea** may also need definitions, a worked example, a diagram, pseudocode with shapes, code, a cost analysis or evidence from experiments.

Exact math and pseudocode are there to drive the intuition in, so place each one right after the intuition it makes precise. Length follows from the argument.

## Voice

Write as a professor to a capable student who knows undergraduate mathematics and introductory ML. The full style is the Professor section of `~/.agents/skills/big-learn/references/styles.md`.

- Use precise technical language and basic abstractions, such as distribution, expectation, subspace, invariance and order of growth. Define each term and symbol once, before its first use.
- Write connected paragraphs, each one step of the argument. Join a premise and its consequence in one sentence.
- Keep the mechanism, the conditions, the numbers and what the evidence does not show.
- Use an analogy only where each part maps to the math, and say where it breaks.

The owner approved this example. Match its density, its symbols and its stated conditions.

Before: "The arithmetic is small, since there is a single new row. The reading is large, since every cached number has to travel from memory to the chip. So the chip sits idle and waits for old keys."

After:

> At decoding step $t \le d$, a layer of width $d$ performs on the order of $bd^2$ multiplications for a batch of $b$ sequences. It reads on the order of $btd$ cached numbers and $d^2$ weights, so it reads about $t/d + 1/b$ numbers per multiplication. An accelerator completes many multiplications in the time it takes to read one number from memory. When $t$ approaches $d$, memory bandwidth therefore sets the duration of the step, and the arithmetic units wait for the cache.

Chapters drafted before 2026-12-29 have an older, choppier voice. Take their notation and components, and take the voice from here.

## Final edit

When the argument is complete, edit the whole chapter in two passes.

1. **Unslop.** Apply `~/.agents/skills/unslop/SKILL.md`. Where it asks for one idea per sentence, the Voice section wins. Cut filler, hype and personified hardware.
2. **Technical writing.** Replace "small", "fast" or "a lot" with a quantity, an order of growth or a comparison. Name the actor, the object and the condition. Check that every "so" and "therefore" follows from what precedes it.

Keep every condition through the edit. A new claim needs a source or a derivation.

## Figures

Use the original diagram from a paper, book, official blog, talk or lecture when it shows the mechanism, architecture or result better than we can. Draw our own SVG for computed values and for ideas no source draws well.

- Save as `public/figures/<chapter-id>/<name>.webp`, cropped, under 300 KB and legible at 390 px. A vector original may stay `.svg`.
- Embed with `<figure><img src="figures/<chapter-id>/<name>.webp" alt="what it shows" /><figcaption>...</figcaption></figure>`.
- In the caption, say what to look at and credit the authors, title and figure, page or timestamp with a link. Label a redrawn figure as ours, after theirs. Record the URL and licence in `docs/reviews/<id>.md`.
- Explain the figure in the text and map its notation to ours.
- In our own figures, plot computed data, label parts directly, and reserve teal for the TinyCLIP route.

## Sources

Prefer official sources: the original paper, the authors' code, vendor documentation, a lab's report. Then textbooks, then respected explainers. Paraphrase them, and list each in `src/sources.json` and on the chapter in `src/graph.ts`.

- Books are in `/mnt/data/vault/books/`, read-only. Start with `bishop.pdf`, `pml-book.pdf` (Murphy), `ISLP_website.pdf`, `understanding-machine-learning-theory-algorithms.pdf`, `bv_cvxbook.pdf` and `CAQA-6e_hennessy-patterson-computer-architecture-2017.pdf`.
- Downloads go in `/home/dietcoke/.t3/projects/ml2/.sources/<source-id>/`, which git ignores. Use this absolute path from every worktree.
- Take equations, numbers and figures from the PDF itself, since a web fetch summary can misquote them.

## Conventions

Use the symbols in `src/notation.md`, plain ASCII prose, straight quotes and sentence case headings. Compute worked examples in `checks/<id>.py`, and label GPU code that was not run. Keep section ids stable, because notes and links depend on them. Leave the A0, A1 and Data exercises unsolved everywhere.
