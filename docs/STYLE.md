# Writing the atlas

**Goal.** The atlas is a set of survey papers, one per chapter, written by a professor for a capable undergraduate. Each one covers its idea comprehensively: where it came from, why it was needed, its main result proved, its variants and rivals compared, the evidence, and where it stops. After reading, the student can rederive the main result, place the idea in its field and tell when it fails.

## Form

Structure a chapter as a survey paper, from the top down. The usual order is:

- **Abstract.** One or two paragraphs before the first section: the problem, the main result and its most important limit.
- **Introduction and history.** The technical problem, how people came to it, and what this chapter establishes. This always fills the first one or two sections. Let it run long enough to give the full context: what the student can already do, the exact point where that fails, the idea that removes the difficulty, and the questions the later sections answer.
- **Core statement.** In the introduction, set the one or two sentences that carry the whole idea in a blockquote that starts with a bold label (`> **The kernel idea.** ...`). Write them as exact statements that a student could quote.
- **Setup.** Definitions, notation and assumptions.
- **The idea and its analysis.** Usually several sections. Give the intuition in words, then the exact math, pseudocode or worked example that makes it precise.
- **Variants and alternatives.** What people changed, why, and what each change costs. Use a table when they share axes of comparison.
- **Evidence.** The experiments that test the claims, including results that cut against them.
- **Limits and open questions.** Every `full` and `standard` chapter has this section.
- **Check yourself.**

Let the idea choose, merge and name the other sections. A light idea may need one observation, its derivation, the result and its conditions. Title each section and subsection with the technical name of its content, as a paper or textbook does: "The maximum-margin hyperplane", "Computational cost and low-rank approximation", "Spectral analysis of the fit". A reader who knows the field should be able to predict the content from the title, so keep images and aphorisms such as "The price of comparing every pair" out of titles.

The app numbers everything, so write titles without numbers. Use `<Section id="margin" title="...">` for a section, `###` for a subsection and `<Ref id="margin" />` to print "Section 2" as a link. Math and code are always visible. Wrap a code block in `<CodeOnly>`, which lets the reader fold it. Tag an equation with `\tag{1}` when the text refers back to it.

**Length.** Write at least 3,000 words of prose for a `full` chapter, 1,800 for `standard` and 800 for `short`, and go past these when the subject has more. Aim for about 30 minutes on the page's own reading time (6,000 words) in a large `full` chapter. When one runs well past that, look for a part that answers a different question and propose it as its own chapter. Earlier drafts were far too thin. Add length through content: another derivation, variant, regime, experiment or piece of history. When a neighbouring chapter owns a topic, give the result needed here and link to it.

## Depth

Start from the chapter's entry in `docs/SPINE.md`, if it has one, and go past the method paper. A `full` chapter also draws on a source for the theory and a later paper that tests, explains or replaces the method. It makes every move below that applies. A `standard` chapter makes at least the first three, and a `short` one the first.

1. **Main result.** Name the one result the chapter exists for. Display it with its assumptions, prove it, then say in words what it means. In a chapter about experiments, it may be a controlled comparison and what that establishes.
2. **Solve it.** For an objective, say what is held fixed, then find the minimiser, the best value it can reach or approach, and the solutions it cannot tell apart. Separate what an unrestricted predictor could do from what the network can learn. For a mechanism, find the regime where it stops working.
3. **Rival.** Take the design a good student would propose first, and show exactly where it fails or what it costs.
4. **Second view.** Derive the result again from another theory, such as projection, estimation, optimisation or information, when that predicts or decides something new.
5. **Generalise.** After a worked example, say what the argument really used and state the general result.
6. **Evidence.** Say what the theory predicts, then whether an experiment agreed. Every reported number tests a claim in the chapter.

This passage shows the depth to aim for. It analyses the hint loss $\tfrac12\lVert SA-H\rVert_F^2$ in `fitnets`, where $S\in\mathbb R^{n\times s}$ holds student features, $H\in\mathbb R^{n\times t}$ teacher features and $A$ is a linear regressor.

> What does this loss ask of the student? Fix $S$ and solve for the regressor first. The best $A$ is a least-squares fit, so $SA$ becomes $P_SH$, the projection of $H$ onto the column space of $S$, and
>
> $$
> \min_A\tfrac12\lVert SA-H\rVert_F^2=\tfrac12\lVert(I-P_S)H\rVert_F^2\ \ge\ \tfrac12\sum_{i>s}\sigma_i(H)^2,
> $$
>
> where $\sigma_1\ge\sigma_2\ge\dots$ are the singular values of $H$. The inequality is the Eckart-Young theorem, since $SA$ has rank at most $s$, and it is an equality when the columns of $S$ span the top $s$ left singular vectors of $H$. The student is therefore never asked for the teacher's $t$ channels. It is asked for the $s$ directions that hold most of the teacher's squared activation, in any basis, which is why the order of the channels never mattered. The bound separates two causes of a high hint loss. Compare the measured loss with $\tfrac12\sum_{i>s}\sigma_i(H)^2$. The part up to the bound comes from the student's width, and no training removes it. The part above it comes from features that miss the best subspace, which training might still improve. When the singular values of $H$ decay quickly, the first part is small. That shows a good subspace of width $s$ exists for this batch, and does not show that the lower layers can learn it. The paper's regressor ends in a nonlinearity, so there the bound is a guide and not a theorem.

## History

The student is curious about how ideas happen. Say who noticed what, when, what people did before, and what the work added. Put this in the introduction, where the problem that the authors faced builds up the concepts the chapter needs. Later sections may add the history of a variant.

Be honest about credit. Separate what a famous paper introduced from what it borrowed, combined, scaled or named. Say what its authors believed that later turned out wrong, and what is still disputed.

Open the original work for each historical claim, or a source that cites it. When sources disagree about a date or priority, give the range or say who claims what. Write "first" only when a source supports it.

From `svm`, checked against the 1995 paper and Royal Holloway's SVM history page:

> The margin is older than the machine that made it famous. Vapnik and Chervonenkis developed the maximum-margin hyperplane in the 1960s, for training data that a hyperplane separates without error. In 1992 Boser, Guyon and Vapnik observed that the method uses the data only through dot products, so a nonlinear function of the dot product can take its place, and the boundary becomes nonlinear without anyone computing the high-dimensional features. That substitution was not new either, since Aizerman, Braverman and Rozonoer had used it in 1964 under the name of potential functions. The paper that everyone cites, by Cortes and Vapnik in 1995, thus introduced neither the margin nor the kernel. It added the soft margin, which allows training errors at a price, and this is what made the method usable on real data, where classes overlap.

## Voice

The student knows linear algebra, probability, calculus, basic optimisation and programming, and has met classification, loss, overfitting and noise. Build on those directly, in precise technical language. The full voice is the Professor section of `~/.agents/skills/big-learn/references/styles.md`.

- **Motivate from the technical problem.** Robustness, ambiguity, cost, variance and identifiability are intuitive enough on their own. An analogy stays only when it explains something the direct statement cannot, and then takes one sentence. Small datasets, real inputs and measured systems are instances of the problem, so use them freely, with plain names such as "class 1".
- **Argue in paragraphs.** Each paragraph is one step, and a sentence may carry a full inference. Vary the length: a long sentence reasons and a short one lands the result.
- **Connect every sentence to the one before it.** Start from what the reader now holds, usually the thing the last sentence ended on, and end on what is new. State the relation in words: "since", "this limitation rests on", "it remains to show". Bring in one new idea per sentence, and give a reason its own sentence when it needs one. Depth comes from more steps of argument, so spend the words that let each step be followed at first reading. The introduction and the history need this most, because the reader has the least to hold on to there.
- **Guide judgement.** Say which step matters most, what is tempting and wrong, and which result is surprising and why. Before a worked example say what to watch for, and after it what it showed.
- **Be exact.** Give a quantity, an order of growth or a comparison in place of "small", "fast" or "a lot". Define each term and symbol before its first use, use one name per thing, and put each condition beside the claim it limits.
- **Open in your own way each time.** Too many drafts begin with "We want".

An opening that motivates, for `svm`. The old one told a story about steering a ship between rocks, which the reader had to translate back into hyperplanes and noise.

> Suppose two classes of training points in $\mathbb R^d$ are linearly separable. Infinitely many hyperplanes $w^\top x+b=0$ then classify them perfectly, so the training error cannot choose between them. Robustness can. If an input may be perturbed by any $\delta$ with $\lVert\delta\rVert\lt r$, a correctly classified $x_i$ keeps its label for every such $\delta$ exactly when its distance to the hyperplane is at least $r$. With labels $y_i=\pm1$, the largest perturbation that all the training points tolerate is therefore the smallest of these distances,
>
> $$
> \gamma(w,b)=\min_i\frac{y_i(w^\top x_i+b)}{\lVert w\rVert},
> $$
>
> which is called the margin. A support vector machine chooses the hyperplane that maximises it. Only the points that attain the minimum at the optimum hold the solution in place, and removing any other point leaves it unchanged. These are the support vectors.

From the introduction of `kernels`. The first version put five facts in five sentences and left the reader to find the argument that joins them.

> *Before.* The obvious objection is cost. With $768$ inputs there are $295{,}296$ squares and pairwise products, and about $76$ million monomials of degree three. Many methods, however, never look at $\phi(x)$ by itself.
>
> *After.* The example needed one extra feature, but in higher dimension the number of features grows quickly. An input with $768$ coordinates has $295{,}296$ squares and pairwise products, and about $76$ million monomials of degree three. Computing such vectors for every example soon becomes impractical, so the method seems to be confined to small feature maps. This conclusion rests on the assumption that the learning algorithm needs the vector $\phi(x)$ itself. Consider what the support vector machine actually used.

How exact to be, in a passage the owner approved. The draft said "The arithmetic is small, since there is a single new row. The reading is large, since every cached number has to travel from memory to the chip."

> At decoding step $t \le d$, a layer of width $d$ performs on the order of $bd^2$ multiplications for a batch of $b$ sequences. It reads on the order of $btd$ cached numbers and $d^2$ weights, so it reads about $t/d + 1/b$ numbers per multiplication. An accelerator completes many multiplications in the time it takes to read one number from memory. When $t$ approaches $d$, memory bandwidth therefore sets the duration of the step, and the arithmetic units wait for the cache.

**Final edit.** Reread the whole chapter for technical precision. Then read the introduction and each section's opening aloud as a lecture, and add the missing step wherever two neighbouring sentences are both true but unconnected. Check that every "so" and "therefore" follows from what precedes it, and that every new claim has a source or a derivation. Cut repetition, hype and filler, and keep the content and its conditions. This is heavy text, so the general `unslop` skill does not apply to it.

## Check yourself

Ask at least one question that needs the main result in a new setting, such as a changed assumption, a limit or a design choice, and answer it with the reasoning.

## Figures

Take figures from the sources: the paper, a book, an official blog, a talk or a lecture. A `full` chapter usually needs several, such as the architecture or geometry, a key result and a comparison. Keep our interactive figures that teach the idea, and draw our own for computed values or when no source shows it. Our own versions of source figures come later (issue #5).

- Save as `public/figures/<chapter-id>/<name>.webp`, cropped, under 300 KB and legible at 390 px. A vector original may stay `.svg`.
- Embed with `<figure><img src="figures/<chapter-id>/<name>.webp" alt="what it shows" /><figcaption>...</figcaption></figure>`.
- In the caption, say what to look at and credit the authors, title and figure, page or timestamp with a link. Record the URL and licence in `docs/reviews/<id>.md`.
- Discuss the figure in the text and map its notation to ours.
- In our own figures, plot computed data, label parts directly, and reserve teal for the TinyCLIP route.

## Sources

Cite as a survey does: name the authors and year in the text, with a link, at the claim they support. Prefer the original paper, the authors' code, vendor documentation or a lab's report, then textbooks, then respected explainers. Paraphrase. List each source in `src/sources.json` and on the chapter in `src/graph.ts`.

- Consult at least two textbooks for every `full` and `standard` chapter in Parts 0 to 2, and one elsewhere when a book covers the topic. Use them for the standard name of each concept, the usual order of the derivation, the alternatives they survey and the history they recall. Books are in `/mnt/data/vault/books/`, read-only. Start with `bishop.pdf`, `pml-book.pdf` (Murphy), `ISLP_website.pdf`, `understanding-machine-learning-theory-algorithms.pdf`, `bv_cvxbook.pdf` and `CAQA-6e_hennessy-patterson-computer-architecture-2017.pdf`.
- Downloads go in `/home/dietcoke/.t3/projects/ml2/.sources/<source-id>/`, which git ignores. Use this absolute path from every worktree.
- Read PDFs as text with `python3 tools/sources.py`: `add <pdf>` extracts one with page numbers and runs OCR only on pages whose text is garbled, `find <regex> [name]` searches everything added, and `page <name> <first> [last]` prints pages. The books listed above are already added. Search first and read only the pages that match. View a page as an image only for a figure or for an equation on a page marked `[OCR]`.
- Take equations, numbers and figures from the PDF itself, since a web fetch summary can misquote them.

## Conventions

Use the symbols in `src/notation.md`, plain ASCII prose, straight quotes and sentence case headings. Compute worked examples and check our own derivations in `checks/<id>.py`. Mark a derivation as ours only after looking for a published one, which gets the credit, and label GPU code that was not run. Keep existing section ids even when a title changes, because notes and links depend on them. Leave the A0, A1 and Data exercises unsolved everywhere.
