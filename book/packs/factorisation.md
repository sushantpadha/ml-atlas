# When does factoring a weight save work?

Research pack for `factorisation`, Part 5. The [Part 5 proposal](https://github.com/sushantpadha/ml-atlas/issues/10#issuecomment-8198097499) fixes the question, size, comparison with adapters and timing test. The [Part 0 follow-up](https://github.com/sushantpadha/ml-atlas/issues/10#issuecomment-8199190974) supplies the two-dimensional example. No earlier chapter or old plan entry bears this id. The proofs below give the calculations in full. Page numbers refer to the linked PDFs. A calculation labelled "worked" follows from the stated inputs, and the timing in section 6 is a local measurement.

## Entry for the book

Put the row after `learned-masks`, beside the other changes to the student's shape. The first line belongs in `rows` in [the graph](../../src/graph.ts), the second in `specific` after registering the new source keys below. Put the calls with the other connections. The parent is a map location. Only the needs list adds prerequisites.

~~~ts
["factorisation", 5, "short", 0, "redundancy", ["redundancy", "low-rank"], "Factoring a deployed layer", "When does factoring a weight save work?", "Replace a dense map by two narrower maps. Count both products, test the discarded directions on real inputs and time the pair."],
factorisation: ["denton14", "svd-llm", "asvd", "lora", "murphy", "mml"],
connect("factorisation", "lora", "The same two shapes can replace the whole weight or supply an update that leaves the base in place.");
connect("factorisation", "ptq", "Both approximations can be graded on the same held-out layer inputs.");
~~~

In [the old plan](../../book/chapter-plans/factorisation.md) append `factorisation` to the satellites of `structured`, whose anchor owns the distinction between removing a parameter and making the dense computation smaller. Add these lines after the `learned-masks` entry. The satellite links to the Part 0 theorem. It needs no change to the TinyCLIP route or move of `lora` to work.

### factorisation

**Core.** A pair of linear maps with intermediate width r confines the outputs before bias to a subspace of dimension at most r. Below the break-even rank both the parameter count and the multiply-add count fall. Accuracy depends on the inputs and latency depends on how the two operations run.

**Form.** Light. Work one 512 by 512 replacement at rank 8. Compare a merged adapter and measure at batch one.

**Math.** For m outputs and n inputs, two factors save weights when r(m+n) < mn. For error E and second moment M the mean squared output error is trace(E M E transpose). Test diag(10,1) with M = diag(0.001,1).

**Resources.** [Denton et al.](https://arxiv.org/pdf/1404.0736#page=3) pp. 3-4, 6-8, 10 for the metric, application and timing. [Wang et al.](https://arxiv.org/pdf/2403.07378#page=4) pp. 4-8 for whitening, compression and throughput.

**Figures.** Put the two deployed shapes beside the additive branch of LoRA. Use the first-layer CPU curve for the speed and error comparison.

**Boundaries.** Part 0 proves truncation. LoRA trains a change. PTQ changes precision. Measure elapsed time before recommending a rank.

## Writing order and preservation

Use a short main page, about 1,300 to 1,700 words. Start with the count in [LoRA, count and merge](../../book/chapters/lora.mdx#L71-L85), then remove the base path. The central question is whether the *same* 8,192 numbers now suffice to serve the whole function. End the introduction with two tests. What must be true about the directions the input uses? How much of the original time can these smaller products save? Show the strict inequality, the direction that is lost, the timing and one published result before the checks. Keep the general solution with calibrated inputs and the longer experiments in an appendix.

This page is absent from the graph and chapter directory at fbddabb. There are no section ids, interactive components, snippets, revision quotations or browser assertions to port. Checked [revision](../../book/exercises/factorisation.yaml), [browser checks](../../checks/browser.mjs), [graph](../../src/graph.ts) and the chapter directory. Suggested ids in order are `replacement`, `count`, `inputs`, `alternatives`, `evidence`, `timing`, `questions` and optional `weighted`. Preserve the original examples at their homes. Link [Where the parameters go, ledger](../../book/chapters/redundancy.mdx), [LoRA, factors](../../book/chapters/lora.mdx), [PTQ, heldout](../../book/chapters/ptq.mdx) and [Structured pruning](../../book/chapters/structured.mdx). The downstream reader should be able to do this without reading about the training of adapters.

## 1. Replacing one trained map

An engineer is offered a file of 8,192 weights for a trained 512 by 512 projection. Can they discard the original 262,144 entries? A file containing two matrices of those shapes could be a correction to a pretrained map or a replacement for it. Ask for the forward expression before adding bytes. The former must have a base at serving time, either stored separately or incorporated into a merged weight. The latter can run by itself. Whether it still solves the task is an experimental question. This is the distinction between [Hu et al., pp. 4-5, Eq. 3 and sec. 4.2](https://arxiv.org/pdf/2106.09685#page=4) and [Denton et al., pp. 3-4, sec. 3.2.1 and p. 8, Table 2](https://arxiv.org/pdf/1404.0736#page=4).

Keep a short history here. [Deisenroth, Faisal and Ong, pp. 136-138, Theorem 4.25](https://mml-book.github.io/book/mml-book.pdf#page=137) credit Eckart and Young (1936) and present the spectral norm version. [Murphy, sec. 7.5.5, PDF p. 294, printed p. 264](https://probml.github.io/pml-book/book1.html) gives the Frobenius minimisation and a storage count. State the minimisation, then compute the error by squaring orthogonal components below. The extracted Eq. 7.201 in the local edition reads like a sum of singular values. That sum is the nuclear norm of the residual. It gives the wrong Frobenius error when two positive values are dropped. Do not transcribe it as a Frobenius identity.

In 2013 [Sainath et al., ICASSP abstract](https://research.ibm.com/publications/low-rank-matrix-factorization-for-deep-neural-network-training-with-high-dimensional-output-targets) proposed factoring the large final weight in speech recognition training. The abstract establishes the problem and date only. [Denil et al., pp. 2-3, sec. 3](https://arxiv.org/pdf/1306.0543#page=3) discuss predicting weights using a dictionary and learned coefficients. A fixed dictionary restricts which subspace the map can choose. This is a useful antecedent if the reader suggests learning fewer weights in the first place. Avoid a priority claim.

[Denton et al. (2014), pp. 3-5 and 8](https://arxiv.org/pdf/1404.0736#page=3) took a trained convolutional network, studied different distances for approximating its weights, and used matrix SVD for the fully connected layers. Their spatial and channel decompositions needed different algorithms. [Hu et al. (2021 preprint), pp. 4-5](https://arxiv.org/pdf/2106.09685#page=4) later exploited a low-rank change to keep adaptation cheap. [Yuan et al., ASVD, pp. 4-6](https://arxiv.org/pdf/2312.05821#page=5) and [Wang et al., SVD-LLM, ICLR 2025, pp. 3-5](https://arxiv.org/pdf/2403.07378#page=4) return to replacing trained maps in language models. They give input activations a role in choosing the approximation. Wang et al., p. 5, credit DRONE (Chen et al., 2021) with an earlier method that reaches the same optimal loss under the input data. Their own contribution there is the incremental second moment, which avoids storing every activation. Do not credit SVD-LLM with the weighted optimum. Denton's Eq. 3 already motivates an input-dependent metric.

Follow [the book's axis convention](../../book/notation.md) and [LoRA's column convention](../../book/chapters/lora.mdx#L9-L17) together. Write $x\in\mathbb R^n$ for one input column, $W\in\mathbb R^{m\times n}$ for the trained weight, $b\in\mathbb R^m$ for its bias and $y=Wx+b$. Use $A\in\mathbb R^{r\times n}$ and $P\in\mathbb R^{m\times r}$ so that $B$ stays free for the batch. Define

$$
u=Ax,\qquad \widehat y=Pu+b,\qquad \widehat W=PA .
$$

For row inputs $X$ of shape $B\times N\times n$ the forward pass is $(XA^\top)P^\top+b$ with broadcast over examples and positions. The intermediate has shape $B\times N\times r$. Store both factors as contiguous arrays, drop the original when serving the replacement alone, and apply the bias once. If there was an activation after the layer, leave it after the second product. No new activation, normalisation or dropout comes between the products. Inserting ReLU even between two scalar identity factors changes the output at $-1$ to zero. An extra fixed first bias $a$ could instead be absorbed into the last bias as $Pa+b$.

Every value of $\widehat y-b$ belongs to the column space of $P$, which has dimension at most $r$. Thus the two maps can reproduce $W$ for every input only if its rank is at most $r$. Conversely write the compact SVD $W=U\Sigma V^\top$. For rank at most $r$, take $P=U\Sigma$ and $A=V^\top$, padding zeros if necessary. This proves sufficiency. A rank-deficient product can still have all entries nonzero. The restriction is on independent output directions, unlike a prescribed pattern of zero coefficients. These are direct consequences of [the SVD construction, pp. 135-138](https://mml-book.github.io/book/mml-book.pdf#page=135).

## 2. Break-even rank

Count real scalar weights at the same precision. One dense row of $m$ outputs takes $mn$ multiply-accumulates. The first product computes $r$ dot products of length $n$, and the second computes $m$ of length $r$. Storing the factors costs $rn+mr$ numbers and applying them costs that many multiply-accumulates per token. Hence, for positive $m,n$,

$$
r(m+n)<mn \quad\Longleftrightarrow\quad r<\frac{mn}{m+n}.
$$

The largest admissible nonnegative integer for strict savings is $\lceil mn/(m+n)\rceil-1$. When this is zero, no positive rank saves weights. One unchanged bias adds $m$ numbers to both sides. With $B N$ independent rows the product counts both multiply by $B N$. This is the count in [Denton, p. 8, Table 2](https://arxiv.org/pdf/1404.0736#page=8) and the complement of the removed fraction in [Wang, p. 7](https://arxiv.org/pdf/2403.07378#page=7). The usual two FLOPs per multiply-accumulate is a convention. Counting literal additions in dot products gives $m(n-1)$ against $r(n-1)+m(r-1)$ before biases. Do not switch conventions midway.

Worked from the issue, $m=n=512$, $r=8$. The threshold is 256. At 256 there is no saving. At 255 there are 261,120 weights. Rank 8 gives two arrays of 4,096, hence 8,192, or $1/32$ of the dense count. At two bytes per number that is 16,384 bytes versus 524,288 bytes, or 16 versus 512 KiB. With one 512-entry bias the counts become 8,704 and 262,656. The saving in entries is unchanged. The ratio changes. If an implementation stores $\Sigma_r$ separately, [Murphy, Eq. 7.200, PDF p. 294](https://probml.github.io/pml-book/book1.html) counts $r(m+n+1)$. Folding the singular values into $P$ once removes the separate array and runtime scaling. The low-rank manifold has redundant coordinates since $(PH)(H^{-1}A)=PA$ for any invertible $r$ by $r$ matrix $H$. The device still stores all $r(m+n)$ entries.

Use this worked ledger before biases. The middle column assumes two-byte weights. The trainable column asks what would be updated during the indicated fit. At inference all these weights are fixed. Offline SVD alone trains zero parameters.

| Representation and possible fit | Deployed bytes | Trainable weights during fit | Multiply-accumulates per input |
| --- | ---: | ---: | ---: |
| Dense, full fine-tune | 524288 | 262144 | 262144 |
| Replacement, refit both factors | 16384 | 8192 | 8192 |
| LoRA, separate paths | 540672 | 8192 | 270336 |
| LoRA, merged after training | 524288 | 8192 before merge | 262144 |

The separate path also adds output vectors. Fold a fixed scale into a factor for this count. An adapter-only download can be 16 KiB while the server holds the base as well. When many tasks share one base, count it once across tasks and specify which adapters are resident. If the base is quantised, multiply each array by its own bytes per element and include scales. Leave that quantisation problem to `ptq` and the adaptation recipe to `lora`. [Hu, pp. 4-5](https://arxiv.org/pdf/2106.09685#page=4) give $W+cPA$. Take $W=I_{512}$, $c=1$ and $PA$ the projector onto the first eight coordinates. The merged matrix has eight diagonal entries 2 and 504 entries 1. Its rank is 512. A replacement using only that projector has rank 8.

A useful rectangular check is $m=2048,n=512$. Break-even is $409.6$, so 409 saves entries and 410 costs more. Even though 410 is below both dimensions, it requires 1,049,600 numbers against 1,048,576. A memory cap of $C$ bytes and element size $s$ imposes $r\le\lfloor(C/s-m)/(m+n)\rfloor$ when keeping one bias and no metadata. This cap says nothing about the rank needed for a given accuracy.

## 3. Which inputs lose their output?

Construct the replacement first, so that there is a specific approximation to grade. Let $q=\min(m,n)$ and order $\sigma_1\ge\cdots\ge\sigma_q\ge0$. For $0<r<q$ choose $P=U_r\Sigma_r$, $A=V_r^\top$. [Murphy, sec. 7.5.5, PDF p. 294](https://probml.github.io/pml-book/book1.html) gives the optimality statement. Link to `low-rank` for the full proof. These formulas and the argument below suffice if that page has yet to be written.

$$
E=W-PA=\sum_{j>r}\sigma_j u_jv_j^\top,\qquad
\|E\|_F^2=\sum_{j>r}\sigma_j^2,\qquad
\|Ex\|_2^2=\sum_{j>r}\sigma_j^2(v_j^\top x)^2 .
$$

Taking the Frobenius inner product of terms $i,j$ gives $(u_i^\top u_j)(v_i^\top v_j)$ before scaling. Cross terms vanish. For the last identity expand $Ex$ in the orthonormal output directions. It follows that $\|Ex\|_2\le\sigma_{r+1}\|x\|_2$, with equality at $v_{r+1}$. [Denton, p. 4, top](https://arxiv.org/pdf/1404.0736#page=4) give the corresponding bound for a matrix of row inputs. A small absolute bound can be as large as the desired output. When $Wx=0$, a ratio to $\|Wx\|$ is undefined. Keep the bias out of the relative test or state how it enters the denominator.

Proof idea for optimality, for the writer. For any candidate $Z$ of rank at most $r$, project onto its column space with orthogonal projector $\Pi$. The two parts $(I-\Pi)W$ and $\Pi W-Z$ are orthogonal. Thus its squared error is at least $\|W\|_F^2-\|\Pi W\|_F^2$. Now $\|\Pi W\|_F^2=\sum_j\sigma_j^2\|\Pi u_j\|^2$. Each coefficient is between zero and one. They sum to at most $r$, by completing the $u_j$ to an orthonormal basis and taking the trace of $\Pi$. Moving any available mass to a larger squared singular value can only improve the sum. The first $r$ directions achieve the upper bound, with $Z=\Pi W$. At a positive tie across the cut there are different optimal subspaces. With a strict gap the leading subspace is fixed. For rank already below the cap the unique zero-error matrix is $W$ even though its factors need not be unique.

Worked example from [Part 0](https://github.com/sushantpadha/ml-atlas/issues/10#issuecomment-8199190974). With $W=\operatorname{diag}(10,1)$ the rank-one SVD gives $P=(10,0)^\top$ and $A=(1,0)$. Relative squared weight error is $1/101$, about 0.99%. Relative weight error is $1/\sqrt{101}$, about 9.95%. On $e_1$ the output stays $(10,0)^\top$. On $e_2$ it changes from $(0,1)^\top$ to $(0,0)^\top$. The relative output error is one. Replacing 10 by a number tending to infinity drives the relative weight error to zero with the same complete failure at $e_2$. This two by two example saves zero parameters. It isolates the error criterion. The rank-8 construction in section 6 gives a version with actual savings.

The second test averages over the input distribution. Fix the bias and let $M=\mathbb E[xx^\top]$ exist. Expand the squared error, write the scalar as a trace, and move the expectation through a finite sum.

$$
\mathbb E\|Ex\|^2
=\mathbb E\,\operatorname{tr}(Exx^\top E^\top)
=\operatorname{tr}(EME^\top)
=\|EM^{1/2}\|_F^2 .
$$

Compare [Denton, p. 3, Eq. 3](https://arxiv.org/pdf/1404.0736#page=3) with [Wang, pp. 4-5, Theorem 3.2](https://arxiv.org/pdf/2403.07378#page=4). Denton folds inputs into rows and puts the square root on the left. Our column map transposes that expression. Using a second moment makes the assumption about centring explicit. If the mean is $\mu$, then $M=\operatorname{Cov}(x)+\mu\mu^\top$ and the extra term in the error is $\|E\mu\|^2$. Dropping the mean changes the problem. A Gaussian assumption is unnecessary. For $M=cI$, $c>0$, multiplying every candidate's objective by $c$ preserves its ordering. For anisotropic inputs a singular direction may receive little energy.

Take $M=\operatorname{diag}(0.001,1)$. Keeping the first coordinate gives $E=\operatorname{diag}(0,1)$ and error $1$. Keeping the second gives $E=\operatorname{diag}(10,0)$ and error $100(0.001)=0.1$. These are expected squared Euclidean norms, summed over output coordinates. Averaging over both output coordinates would halve them. To realise this exactly with a calibration set, use the two rows $(\sqrt{0.002},0)$ and $(0,\sqrt2)$ with equal weights. The average outer product is $M$. Add their negatives at the same frequencies if a centred example is needed. For $M=\operatorname{diag}(a,1)$ the switch occurs at $a=0.01$. Compare $\sqrt{100a}$ with 1 in $WM^{1/2}$. This proves the preferred coordinate is globally optimal among rank-one choices, including rotated choices, by the argument in the appendix.

Grade the same approximation after a shift. If the calibration law has $a=0.001$ and deployment has $a=1$, the second-coordinate solution now incurs 100, while the original truncation incurs 1. If the target class depends only on the sign of the discarded coordinate, even a small *average* output error can hide a lost class decision. For example, take $x=(1,\pm\epsilon)$ with equally probable signs, $W$ as above, and predict the sign of output two with a positive tie rule. The dense rule is always correct for $\epsilon>0$. Rank one gives accuracy $1/2$ with squared error $\epsilon^2$. This construction is a check on what a mean estimates. Include a task metric alongside the layer metric.

## 4. Alternatives under a fixed budget

Use the baseline in [PTQ, heldout](../../book/chapters/ptq.mdx#L80-L107). Cache the actual inputs to this projection in evaluation mode with the same normalisation, residual stream and token selection it sees when serving. Use a calibration split to choose the factors. Run candidate and reference on identical fresh inputs to report $\sum_i\|Ex_i\|^2/\sum_i\|Wx_i\|^2$ when the denominator is positive. This energy ratio differs from the mean of individual ratios. The latter can be undefined on individual zero outputs. Weight sequences equally if the target is an average per request, or positions equally for an average per token. State which one. Then evaluate the *whole* modified model on a separate task split. Each later layer now sees changed inputs. Compare to the unmodified model on the same examples.

Use plain truncated SVD when only weights are available. A thin SVD of an $m$ by $n$ dense matrix by conventional dense elimination costs on the order of $mn\min(m,n)$ operations offline. This order follows by reducing a column and a row of the remaining rectangle at each of $\min(m,n)$ stages, with work proportional to the active area. Retaining the leading terms after computing all of them does not save that preparation. Amortise this cost across calls. When the spectrum is flat, the retained squared energy is only $r/q$. An identity matrix in 512 dimensions loses $504/512$ of its squared Frobenius norm at rank 8.

Use diagonal scaling when inputs are available but a full second moment is too large. [Yuan et al., p. 5, Eqs. 3-8 and p. 6](https://arxiv.org/pdf/2312.05821#page=5) write $W=(WS)S^{-1}$, with a positive diagonal scale built from a power of channel mean absolute activation. Truncate $WS$ and absorb the inverse into the right factor. Estimating those means from $L$ tokens takes $Ln$ absolute values and $n$ accumulators. Scale the columns in $mn$ multiplications. A zero channel needs an explicit convention such as a positive floor. That convention is a choice here. Diagonal scaling cannot reproduce correlations between channels. Using the root mean square per input instead makes this the exact solution for a *diagonal* second moment. The mean absolute activation raised to an arbitrary power has no such general guarantee.

With representative data and reliable second moments, use the full weighted fit in the appendix. [Wang, pp. 4-5](https://arxiv.org/pdf/2403.07378#page=4) use Cholesky whitening and also describe a sequential update to account for earlier changes. Forming the moment directly needs $O(Ln^2)$ operations and $O(n^2)$ storage, followed by a dense factorisation of order $n^3$ and a multiply of order $mn^2$ before SVD. At $n=4096$ a square FP32 moment alone holds 16,777,216 entries or 64 MiB. The extra statistics are offline. The deployed product has the same two shapes for any of these rank choices. Output fitting, activation-aware scaling and gradient updates are different interventions. Record which was used.

Use structured pruning if the goal is to remove existing hidden units and the next layer accepts the corresponding cut. [Structured pruning](../../book/chapters/structured.mdx) keeps the original nonlinearity between two altered layers. Here a new width appears *inside* one linear map and all external dimensions stay fixed. A following residual addition therefore still has the right shape. If reduced precision meets the byte target and a suitable kernel exists, compare [PTQ](../../book/chapters/ptq.mdx) at matched bytes. A low-bit dense matrix can retain full rank. Conversely factorising a weight changes the function even in infinite precision if its rank exceeds the cap. For task adaptation with a common base, compare [LoRA](../../book/chapters/lora.mdx#L71-L85). Do not count a small update as a small standalone inference graph.

## 5. Measurements in the papers

Use the first paragraph on the short page. The rest provides optional evidence and the conditions behind the figures.

[Denton et al., p. 6, sec. 4 and p. 8, Table 2](https://arxiv.org/pdf/1404.0736#page=8) evaluated a network trained on ImageNet 2012 against 20,000 validation images. The paper says classification results use fine-tuning unless stated otherwise, with fewer than two passes. For the first fully connected layer, rank 250 reduced weights by their reported factor of 13.4 with a reported 0.8394% increase in error. Rank 950 reduced them by 3.5 with 0.09% increase. Preserve their column heading and units. These are layer weight reductions and network error changes. The paper does not give a 13.4-fold end-to-end speed measurement for the fully connected example.

The two convolutional layers illustrate why timing is separate. [Denton, pp. 4-5, Fig. 1 and Table 1](https://arxiv.org/pdf/1404.0736#page=4) use an intermediate set of colour channels in the first layer. Each spatial filter operates on just one of those channels. At each location project RGB to $C'$ channels, then apply a single-channel spatial kernel for each output. With $F$ output filters and $k$ by $k$ kernels, the original uses $3k^2F$ weights. The replacement uses $3C'+k^2F$. At $C'=6,k=7,F=96$ the two counts are 14,112 and 4,722. That ratio of 2.99 agrees with the rounded 3 in Table 2. Account separately for the number of locations at which each stage runs when strides differ. The later layer groups input and output channels and approximates each group pair. The rank of a matrix unfolding is a different restriction from a sum of outer products across all tensor modes. Part 0's matrix optimality does not prove optimality for their greedy tensor procedure.

[Denton, pp. 6-7, Figs. 3-4](https://arxiv.org/pdf/1404.0736#page=7) report examples of 2 to 2.5 times measured speedup with under 1% loss in classification performance for the individual convolutions. The CPU comparison used Eigen with MKL and multithreading, the GPU used CUDA on a Titan. For the second convolution the CPU and GPU decompositions differ. Use the left panel of Fig. 3. The right panel repeats the CPU title despite the caption. [Supplement p. 10, Table 3](https://arxiv.org/pdf/1404.0736#page=10) times a batch of 128 over eight runs. The three fully connected entries occupy 2.93%, 0.55%, 0.13% on CPU and 0.66%, 0.14%, 0.06% on GPU. In that GPU breakdown even deleting their entire time could improve total speed by only $1/(1-0.0086)\approx1.0087$ if all other times stay fixed. The text on p. 6 counts four convolutions and Table 3 labels five. Refer to the actual rows without asserting a consistent layer count.

For a later test use [Wang et al., pp. 6-7, Table 1 and definition of compression ratio](https://arxiv.org/pdf/2403.07378#page=6). Their $R_w=1-r(m+n)/(mn)$ is the fraction removed at a matrix. At the reported 20% setting for LLaMA-7B the original WikiText-2 perplexity is 5.68. Plain SVD gives 20,061, ASVD 11.14, whitening alone 7.94, and the full SVD-LLM procedure 7.73. At 40%, the last two give 13.73 and 9.27. Their six-task average accuracy at 20% is 0.57 dense, 0.03 plain, 0.45 ASVD, 0.49 whitening and 0.55 full. These figures are from one paper's comparison. A smaller perplexity is better. Neither form restores the original score. Calibration used 256 WikiText-2 samples. The authors also describe 50K Alpaca examples for parameter update on p. 6. Use the whitening-only row when discussing the algebra in isolation.

[Wang, p. 8, Fig. 3](https://arxiv.org/pdf/2403.07378#page=8) report tokens per second for LLaMA-7B on an A100 and an EPYC 7643. Across the plotted conditions gains depend on batch size and sequence length. Those bars cannot answer how many microseconds a single 512 by 512 layer takes at batch one. In particular, a throughput comparison that changes batch size also changes reuse of each weight. Keep the two experiments separate.

## 6. Batch-one timing

The issue asks for an actual measurement before a speed claim. This worked microbenchmark ran on 2026-12-30, Linux x86-64, AMD Ryzen 7 7840HS, PyTorch 2.15.0+cu132 on CPU, one PyTorch thread, eager FP32 inference. It compares one row with no bias and preformed weights, two transpose views and two products on the thin path against one of each on the dense path. Both include Python dispatch and output allocation. It measures repeated calls with warm data. The dense matrix has a known spectrum so that $P,A$ are its truncated factors in exact arithmetic. It is synthetic. No actual checkpoint quality follows from these times.

The first eight singular values are 9 down to 2. The ninth is 1, the rest zero. The squared relative Frobenius error is $1/(1^2+\cdots+9^2)=1/285$. Input $V[:,8]$ in zero-based indexing loses its entire unit output, just as in the two-dimensional case. Test numerical implementation by comparing the thin path to the explicitly rebuilt *approximation*. The maximum absolute difference was $6.56\times10^{-7}$ on the sampled input. The discrepancy against $W$ also includes the deliberately discarded term.

Each measured block calls the same function 1,000 times. Alternate order, discard the first two blocks per function, use the median and inclusive quartiles over the remaining 20 block means. The units are microseconds per call, since nanoseconds divided by $1000\times1000$ converts both block size and time. Three runs on the same machine and day gave these medians.

| Run | Dense | Factored | Ratio of medians |
| --- | ---: | ---: | ---: |
| First session, dense quartiles 21.71 to 24.97 | 23.46 | 3.94 | 5.9 |
| Repeat 1, dense quartiles 19.08 to 19.24 | 19.14 | 3.71 | 5.2 |
| Repeat 2, dense quartiles 18.78 to 18.96 | 18.86 | 3.76 | 5.0 |

Report about five to six times and give the configuration. The dense time moved by a fifth between sessions, so a single ratio to three digits would mislead. The counts predict 32 times fewer multiply-accumulates, and the measured gain is a fifth or less of that. This run does not separate the causes. Fixed dispatch and allocation cost, paid twice on the thin path, is a plausible one, and repeating the test at larger widths would check it. The CPU test uses four bytes per weight, twice the ledger's illustrative two.

The complete script is [factorisation-check.py](factorisation-check.py). Copy it into `checks/factorisation.py` if citing the measurements. Do not assert a speed threshold in a test. Keep timing behind an explicit benchmark option if the normal checks must be deterministic.

~~~python
import platform, statistics, time, torch
torch.set_num_threads(1)
torch.manual_seed(10)
print(platform.platform(),torch.__version__)
with torch.inference_mode():
    U = torch.linalg.qr(torch.randn(512,512)).Q
    V = torch.linalg.qr(torch.randn(512,512)).Q
    s = torch.cat((torch.arange(9.,1.,-1.),torch.tensor([1.]),torch.zeros(503)))
    W = ((U*s) @ V.T).contiguous()
    P = (U[:,:8]*s[:8]).contiguous()
    A = V[:,:8].T.contiguous()
    x = torch.randn(1,512)
    dense = lambda: x @ W.T
    thin = lambda: (x @ A.T) @ P.T
    print((thin()-x@(P@A).T).abs().max().item())
    def block(f):
        start = time.perf_counter_ns()
        for _ in range(1000):
            f()
        return (time.perf_counter_ns()-start)/1e6
    times = {dense:[], thin:[]}
    for j in range(22):
        for f in ((dense,thin) if j%2==0 else (thin,dense)):
            t = block(f)
            if j>=2: times[f].append(t)
    for t in times.values():
        print(statistics.median(t),statistics.quantiles(t,n=4,method="inclusive"))
~~~

Read the result against the whole model. If the layer takes a fraction $f$ of the original time and becomes $s$ times faster, the total becomes $1/(1-f+f/s)$ times faster when nothing else changes. At $f=0.1,s=5$ the gain is $1/0.92\approx1.087$. At infinite $s$ it is only $1/0.9\approx1.111$. This is the calculation behind the bound from Denton's Table 3 in section 5. A latency claim about a model needs $f$ as well as $s$.

At larger batches the comparison can change. Wang's Figure 3(a), read by eye, shows about 1,000 tokens per second for the original LLaMA-7B at batch 64 and about 2,200 at $R_w=80\%$. The weight count fell by five and throughput rose by about 2.2. At $R_w=20\%$ the bars are nearly equal. The vertical axis starts at 800, so bar heights exaggerate the ratios. The smallest batch is 64.

## 7. Checks for the reader

Place hidden answers in `questions`. The last one applies the main result in a new setting.

1. **A 512 by 512 layer is replaced at rank 300. Is the model smaller?** No. The factors hold $300\cdot1024=307{,}200$ numbers against 262,144. Rank 300 is below 512, and the break-even rank is 256.
2. **A colleague merges a rank 8 adapter into its base and reports a layer 32 times smaller. What happened?** They counted the adapter. The merged matrix has 262,144 entries and can have full rank.
3. **The relative weight error is 10%. Bound the relative output error.** No bound below one follows. For $\operatorname{diag}(10,1)$ at rank one the weight error is 9.95% and the output error on $(0,1)$ is 100%.
4. **A layer takes 3% of the run time. What can factoring it gain?** At most $1/0.97\approx1.031$ for the whole model, even if the layer became free. It can still save memory.
5. **An MLP maps 768 to 3072 and back to 768. Each map is factored at rank 256. Count the weights, and compare with halving the hidden width.** Each map has 2,359,296 weights, and its factors hold $256\cdot3840=983{,}040$, a ratio of 2.4. Halving the hidden width leaves 1,179,648 per map. Factoring keeps all 3072 activations and restricts what enters and leaves them. Pruning removes activations and keeps the surviving maps unrestricted. The counts cannot say which loses less accuracy.

## 8. Appendix: the best rank-r map for given inputs

**Statement.** Let $W\in\mathbb R^{m\times n}$ and let $M=\mathbb E[xx^\top]$ be finite. Take any square $S$ with $SS^\top=M$. Among maps $Z$ of rank at most $r$, the smallest $\mathbb E\|(W-Z)x\|^2$ equals $\sum_{j>r}\sigma_j(WS)^2$. If $M$ is invertible, a minimiser is $Z=[WS]_rS^{-1}$, where $[C]_r$ keeps the first $r$ singular terms of $C$.

**Proof.** By section 3 the loss is $\operatorname{tr}\big((W-Z)SS^\top(W-Z)^\top\big)=\|WS-ZS\|_F^2$. The matrix $ZS$ has rank at most $r$, so the truncation theorem gives the lower bound. When $S$ is invertible, $Z=[WS]_rS^{-1}$ has rank at most $r$ and satisfies $ZS=[WS]_r$, which attains the bound. $\square$

**A singular second moment.** Every row of $[WS]_r$ lies in the row space of $S$, because its right singular vectors with nonzero singular value do. Hence $[WS]_rS^+S=[WS]_r$, and $Z=[WS]_rS^+$ attains the bound. The value of $Z$ on directions the calibration inputs never used does not affect the loss. For $M=\operatorname{diag}(0,1)$ and $W=\operatorname{diag}(10,1)$ the construction gives $Z=\operatorname{diag}(0,1)$. The loss is zero on this law and 100 on a law with $M=I$. The check recomputes both. For $\lambda>0$ one can instead factor $M+\lambda I$. Expanding the trace shows exactly what changes. The new objective is $\mathbb E\|(W-Z)x\|^2+\lambda\|W-Z\|_F^2$. Every unseen direction now has some weight. In the earlier diagonal case with $a=0.001$, the weighted squared stretches are $100(0.001+\lambda)$ and $1+\lambda$. They tie at $\lambda=0.9/99$. Even a small regularisation term can reverse the choice.

**Factors.** With $WS=U\Sigma V^\top$ take $P=U_r\Sigma_r$ and $A=V_r^\top S^{-1}$. Solve a triangular system when $S$ is a Cholesky factor. Any two square roots satisfy $S'=SQ$ with $Q$ orthogonal when $M$ is invertible, so the singular values agree. The left singular vectors can rotate inside a tied subspace. With a gap at $r$ the leading projector is unique and the resulting $Z$ is unchanged. [Wang et al., pp. 4-5, Theorem 3.2 and Corollary 3.3](https://arxiv.org/pdf/2403.07378#page=4) prove the calibration-set version with $SS^\top=XX^\top$, without dividing by the number of inputs.

**Diagonal case.** For $M=\operatorname{diag}(s_1^2,\ldots,s_n^2)$ with positive entries, $S=\operatorname{diag}(s_1,\ldots,s_n)$ is exact. This is scaling by the root mean square of each channel.

**Example where the diagonal is not enough.** Let $W=\operatorname{diag}(2,1)$ and let both inputs have second moment 1 and cross moment 0.9. The dense output has energy 5. Diagonal scaling is the identity here, so it agrees with plain truncation and keeps the first coordinate. Its loss is 1. Full weighting gives loss 0.1569 with the map

$$
Z\approx\begin{pmatrix}1.640&0.384\\0.768&0.180\end{pmatrix}.
$$

The full method mixes both inputs. Correlation makes the output lie close to a line, and projection onto that line preserves more output energy than projection onto the first axis. The closed form follows from $\det(WMW^\top)=4(1-0.81)=0.76$ and trace 5, so the smaller eigenvalue is $(5-\sqrt{25-3.04})/2\approx0.1569$. The script checks both cases and the switch at $a=0.01$.

**What this does not prove.** The theorem concerns one linear layer and one input law. Replacing a layer changes the inputs of later layers. It says nothing about the loss after the final nonlinearity, about refitting, or about ranks chosen jointly across layers.

## 9. A comparison with structured pruning

[Wang et al., p. 10, Table 7](https://arxiv.org/pdf/2403.07378#page=10) compare LLaMA-7B on WikiText-2 at equal weight memory. Perplexities at 10, 9, 8 and 7 GB are 9.88, 12.21, 18.94 and 21.68 for LLM-Pruner, 8.78, 12.73, 16.39 and 27.41 for SliceGPT, and 7.92, 8.18, 8.33 and 9.63 for SVD-LLM. The original has 13.5 GB and perplexity 5.68 (p. 6). These numbers favour factoring here. They come from the authors of the factoring method, use WikiText-2 for calibration and evaluation without establishing that the samples overlap, and include their parameter update. They do not show that factoring beats pruning in general or at equal latency.

The paper has one internal mismatch to avoid. For whitening alone at 40%, Table 1 (p. 6) prints 13.73 and Table 4 (p. 9) prints 13.11. Quote Table 1 and name it, or use the 20% row, where both tables print 7.94.

## 10. Figures

All are in `public/figures/factorisation/`, under 46 KB and checked at 390 px. Use two or three on a short page.

| File | Caption to use | Source |
| --- | --- | --- |
| `lora-fig1-reparametrisation.webp` | The adapter runs beside the dense weight and is added to its output. The orange path has the shapes of our replacement. To serve without the blue path we must fit the factors to the whole weight. Their $B$ is our $P$. | [Hu et al., Figure 1, p. 1](https://arxiv.org/pdf/2106.09685#page=1) |
| `denton14-fig1-decomposition.webp` | A first convolution split in two. RGB is mixed into a few intermediate channels at each pixel, then each output filter reads one of those channels. | [Denton et al., Figure 1(a), p. 4](https://arxiv.org/pdf/1404.0736#page=4) |
| `denton14-fig3-speedup-loss.webp` | Measured CPU speedup against loss of accuracy for the first layer. Fewer intermediate channels $C'$ run faster. Compare the three points at $C'=8$. The data metric and then fine-tuning reduce the measured loss. | [Denton et al., Figure 3, left, p. 7](https://arxiv.org/pdf/1404.0736#page=7) |
| `svd-llm-fig2-whitening.webp` | The plot shows a Frobenius norm. After whitening, its square is the sum of the squared discarded singular values. Dropping 0.9 and 0.1 costs less than dropping 2.4 and 0.1. | [Wang et al., Figure 2(b), p. 4](https://arxiv.org/pdf/2403.07378#page=4) |
| `svd-llm-fig3-throughput.webp` | Tokens per second for LLaMA-7B at sequence length 32. The ratio is the fraction of weights removed. The vertical axes start above zero, so read values and not bar heights. | [Wang et al., Figure 3(a) and (c), p. 8](https://arxiv.org/pdf/2403.07378#page=8), rearranged |

Draw one figure ourselves for `replacement`: three forward paths side by side with widths 512, 8, 512. They are the dense layer, the factored layer and the dense layer plus adapter, each labelled with its row of the ledger.

## 11. New source keys

Register these in `book/sources.json` with an `opened` date. `lora`, `mml` and `murphy` exist.

~~~json
"denton14": {"title": "Exploiting Linear Structure Within Convolutional Networks for Efficient Evaluation", "authors": "Denton et al.", "year": 2014, "url": "https://arxiv.org/pdf/1404.0736", "bestFor": "Factoring trained layers, with a data-dependent metric and layer timings"},
"asvd": {"title": "ASVD: Activation-aware Singular Value Decomposition for Compressing Large Language Models", "authors": "Yuan et al.", "year": 2023, "url": "https://arxiv.org/pdf/2312.05821", "bestFor": "Diagonal activation scaling before truncation"},
"svd-llm": {"title": "SVD-LLM: Truncation-aware Singular Value Decomposition for Large Language Model Compression", "authors": "Wang et al.", "year": 2025, "url": "https://arxiv.org/pdf/2403.07378", "bestFor": "Whitened truncation, perplexity and throughput of factored language models"}
~~~

## 12. Not opened or not verified

- Sainath et al. (2013): abstract only. DRONE (Chen et al., 2021): known only through Wang et al. Eckart and Young (1936): through the textbooks.
- Values from Wang's Figure 3 are read by eye.
- The timing covers one CPU, one thread and one synthetic matrix. No GPU timing and no trained checkpoint were tested.
- Whether the pruning baselines in Wang's Table 7 were also updated on data was not checked.
- The QLoRA example the issue mentions belongs in `lora`: a quantised frozen base with adapters in higher precision. It is not collected here.
- Denton's text counts four convolutional layers (p. 6), and Table 3 lists five (p. 10).
