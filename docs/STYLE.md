# Writing the atlas

**Goal.** A technical reader finishes a chapter able to say why the idea had to exist, rederive its main result, and tell when it fails. Everything below serves that.

## Let the idea decide the form

Go from the top down. First give the motivation: what we want, and what stands in the way. Then give the intuition: the observation that removes the obstacle, and why it works. Then make it exact.

Leave a part out only when this idea has nothing to say there. Two chapters of the same tier may look nothing alike.

- **A light idea** can be one observation. "This computation gets cheaper once you notice that the sum factors." The derivation follows, then the result, its conditions and its limits, and the chapter ends.
- **A heavy idea** may also need definitions, a worked example, a diagram, pseudocode with shapes, code, a cost analysis or evidence from experiments.

Exact math and pseudocode are there to drive the intuition in, so place each one right after the intuition it makes precise.

Length follows from the argument, and depth needs room. Expect about 2,000 to 3,500 words of prose for a `full` chapter, 1,200 to 2,000 for `standard` and up to 800 for `short`. A `full` chapter under 2,000 words usually stopped at the first equation.

## Depth

A paper says what its authors did. A chapter explains why it works, so it has to go past the paper. Start from the entry in `docs/SPINE.md`, which is the minimum, and take the idea further with these moves. A `full` chapter makes every move that applies, a `standard` one makes at least the first three, and a `short` one makes the first.

1. **Main result.** Name the one result the chapter exists for. State it as a displayed claim with its assumptions, prove it, then say in words what it means. In a chapter about experiments, the main result may be a controlled comparison and what it does and does not establish. In an exercise it may be the test that an answer must pass.
2. **Solve it.** Once an objective is on the page, say what is held fixed, and find what minimises it, the best value it can reach or approach, and the different solutions it cannot tell apart. Keep what an unrestricted predictor could do apart from what the network can learn. Once a mechanism is on the page, find the regime where it stops working.
3. **Rival.** Take the design a good student would propose first, and show exactly where it fails or what it costs.
4. **Second view.** Derive or explain the result again from a theory the reader may already know, such as projection, estimation, optimisation or information. Include it only when it predicts or decides something that the first did not.
5. **Generalise.** After a worked example, say what varied, what the argument really used, and the general statement that follows.
6. **Evidence.** Say what the theory predicts, then give the experiment that tests it and whether it agreed. Leave out a reported number that tests nothing in the chapter.
7. **Origins.** Say where the idea came from and what became of it, as the next section describes.

Read past the method paper. A `full` chapter also uses a source on the theory and a later paper that tests, explains or replaces the method. Mark a derivation of ours as ours and check it in `checks/<id>.py`.

This passage shows the depth to aim for. It follows the hint loss $\tfrac12\lVert SA-H\rVert_F^2$ in `fitnets`, where $S\in\mathbb R^{n\times s}$ holds student features, $H\in\mathbb R^{n\times t}$ teacher features and $A$ is a linear regressor. The present chapter gives the two gradients and stops.

> What does this loss ask of the student? Fix $S$ and solve for the regressor first. The best $A$ is a least-squares fit, so $SA$ becomes $P_SH$, the projection of $H$ onto the column space of $S$, and
>
> $$
> \min_A\tfrac12\lVert SA-H\rVert_F^2=\tfrac12\lVert(I-P_S)H\rVert_F^2\ \ge\ \tfrac12\sum_{i>s}\sigma_i(H)^2,
> $$
>
> where $\sigma_1\ge\sigma_2\ge\dots$ are the singular values of $H$. The inequality is the Eckart-Young theorem, since $SA$ has rank at most $s$, and it is an equality when the columns of $S$ span the top $s$ left singular vectors of $H$. The student is therefore never asked for the teacher's $t$ channels. It is asked for the $s$ directions that hold most of the teacher's squared activation, in any basis, which is why the order of the channels never mattered. The bound separates two causes of a high hint loss. Compare the measured loss with $\tfrac12\sum_{i>s}\sigma_i(H)^2$. The part up to the bound comes from the student's width, and no training removes it. The part above it comes from features that miss the best subspace, which training might still improve. When the singular values of $H$ decay quickly, the first part is small. That shows a good subspace of width $s$ exists for this batch, and does not show that the lower layers can learn it. The paper's regressor ends in a nonlinearity, so there the bound is a guide and not a theorem.

## Origins

The reader is curious about how ideas happen. Tell them who noticed what, when, what people did before, and what the work added. This often makes the best introduction, because the problem that its authors faced is the motivation. Let it build up the concepts the chapter needs, then hand over to the argument.

Be honest about credit. Separate what a famous paper introduced from what it borrowed, combined, scaled or named, and say so when the idea was not new. Say what the authors believed that later turned out wrong, and what is still disputed or unexplained.

Take each claim about history from the original work, or from a source that cites it, and open that source. Papers disagree about dates and priority. When they do, give the range or say who claims what. Write "first" only when a source supports it.

An example for `svm`, checked against Cortes and Vapnik's paper and Royal Holloway's SVM history page (sources there date the margin between 1962 and 1965):

> The margin is older than the machine that made it famous. Vapnik and Chervonenkis developed the maximum-margin hyperplane in the 1960s, for training data that a hyperplane separates without error. In 1992 Boser, Guyon and Vapnik observed that the method uses the data only through dot products, so a nonlinear function of the dot product can take its place, and the boundary becomes nonlinear without anyone computing the high-dimensional features. That substitution was not new either, since Aizerman, Braverman and Rozonoer had used it in 1964 under the name of potential functions. The paper that everyone cites, by Cortes and Vapnik in 1995, thus introduced neither the margin nor the kernel. It added the soft margin, which allows training errors at a price, and this is what made the method usable on real data, where classes overlap.

## Voice

Write as a professor to a capable undergraduate. The reader already knows linear algebra, probability, calculus, basic optimisation and programming, and has met classification, loss, overfitting and noise. Use those ideas as the starting point. The full style is the Professor section of `~/.agents/skills/big-learn/references/styles.md`.

- Use precise technical language and basic abstractions, such as distribution, expectation, subspace, invariance and order of growth. Define each term and symbol once, before its first use.
- Write connected paragraphs, each one step of the argument. Join a premise and its consequence in one sentence.
- Keep the mechanism, the conditions, the numbers and what the evidence does not show.
- Guide the reader's judgement. Say which step is the important one, what is tempting and wrong, and which result is surprising and why.
- Vary the sentences. A long one carries reasoning and a short one lands the result. A run of flat statements of equal length reads as notes.
- Before a worked example, say what to watch for. After it, say what it showed. Keep only the numbers that show it.
- Put a condition beside the claim it limits, once. Gather what remains into one passage on limits.
- End on what the reader can now do or recognise, such as the cue in a new problem that calls for this idea.

### Motivate from the technical problem

Open on the real problem, in terms the reader knows. Robustness, ambiguity, cost, variance and identifiability are intuitive enough to motivate an idea on their own.

For any story or analogy, write the direct technical statement beside it. If the reader would follow the statement, keep that and delete the story. An analogy stays only when it explains something the statement cannot, and then it takes one sentence. A concrete instance of the problem is not an analogy, so small datasets, real inputs and measured systems are welcome. Give them plain names such as "class 1" and "feature 2", or use a realistic task.

Before, from `svm`: "A chart shows rocks on both sides of a passage. You must announce one straight course. Which one would you give to a captain who cannot steer perfectly?" The reader has to translate rocks into examples, the course into a hyperplane and the captain into noise, and learns nothing from the trip.

After:

> Suppose two classes of training points in $\mathbb R^d$ are linearly separable. Infinitely many hyperplanes $w^\top x+b=0$ then classify them perfectly, so the training error cannot choose between them. Robustness can. If an input may be perturbed by any $\delta$ with $\lVert\delta\rVert\lt r$, a correctly classified $x_i$ keeps its label for every such $\delta$ exactly when its distance to the hyperplane is at least $r$. With labels $y_i=\pm1$, the largest perturbation that all the training points tolerate is therefore the smallest of these distances,
>
> $$
> \gamma(w,b)=\min_i\frac{y_i(w^\top x_i+b)}{\lVert w\rVert},
> $$
>
> which is called the margin. A support vector machine chooses the hyperplane that maximises it. Only the points that attain the minimum at the optimum hold the solution in place, and removing any other point leaves it unchanged. These are the support vectors.

### Density

The owner approved this example. Match its density, its symbols and its stated conditions.

Before: "The arithmetic is small, since there is a single new row. The reading is large, since every cached number has to travel from memory to the chip. So the chip sits idle and waits for old keys."

After:

> At decoding step $t \le d$, a layer of width $d$ performs on the order of $bd^2$ multiplications for a batch of $b$ sequences. It reads on the order of $btd$ cached numbers and $d^2$ weights, so it reads about $t/d + 1/b$ numbers per multiplication. An accelerator completes many multiplications in the time it takes to read one number from memory. When $t$ approaches $d$, memory bandwidth therefore sets the duration of the step, and the arithmetic units wait for the cache.

Chapters drafted before 2026-12-29 have an older, choppier voice. Take their notation and components, and take the voice from here.

## Final edit

When the argument is complete, edit the whole chapter for technical precision. Replace "small", "fast" or "a lot" with a quantity, an order of growth or a comparison. Name the actor, the object and the condition. Define each term before its first use, and use one name per thing. Check that every "so" and "therefore" follows from what precedes it. Cut hype and filler.

This is heavy text, and the general `unslop` skill does not apply to chapters. A sentence may carry a full inference, and a chapter should come out of the edit about as long as it went in.

Keep every condition through the edit. A new claim needs a source or a derivation.

## Self-check questions

Ask at least one question that needs the main result in a new setting, such as a changed assumption, a limit or a design choice, and answer it with the reasoning. Recall questions alone show only that the page was read.

## Figures

Use the original diagram from a paper, book, official blog, talk or lecture when it shows the mechanism, architecture or result better than we can. Draw our own SVG for computed values and for ideas no source draws well.

- Save as `public/figures/<chapter-id>/<name>.webp`, cropped, under 300 KB and legible at 390 px. A vector original may stay `.svg`.
- Embed with `<figure><img src="figures/<chapter-id>/<name>.webp" alt="what it shows" /><figcaption>...</figcaption></figure>`.
- In the caption, say what to look at and credit the authors, title and figure, page or timestamp with a link. Label a redrawn figure as ours, after theirs. Record the URL and licence in `docs/reviews/<id>.md`.
- Explain the figure in the text and map its notation to ours.
- In our own figures, plot computed data, label parts directly, and reserve teal for the TinyCLIP route.

## Sources

For a claim about origins, open the original paper even when a textbook retells it. Otherwise prefer official sources: the original paper, the authors' code, vendor documentation, a lab's report. Then textbooks, then respected explainers. Paraphrase them, and list each in `src/sources.json` and on the chapter in `src/graph.ts`.

- Books are in `/mnt/data/vault/books/`, read-only. Start with `bishop.pdf`, `pml-book.pdf` (Murphy), `ISLP_website.pdf`, `understanding-machine-learning-theory-algorithms.pdf`, `bv_cvxbook.pdf` and `CAQA-6e_hennessy-patterson-computer-architecture-2017.pdf`.
- Downloads go in `/home/dietcoke/.t3/projects/ml2/.sources/<source-id>/`, which git ignores. Use this absolute path from every worktree.
- Take equations, numbers and figures from the PDF itself, since a web fetch summary can misquote them.

## Conventions

Use the symbols in `src/notation.md`, plain ASCII prose, straight quotes and sentence case headings. Compute worked examples in `checks/<id>.py`, and label GPU code that was not run. Keep section ids stable, because notes and links depend on them. Leave the A0, A1 and Data exercises unsolved everywhere.
