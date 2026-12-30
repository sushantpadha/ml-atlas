# Source pack: `soft-labels`

"Ours" marks a derivation or example made for this pack. No novelty is claimed for any of them. They were checked numerically in an inline script (not saved), and each proof is complete as written. "p." means the PDF page of the linked file. For the arXiv files it equals the printed page.

## 0. Assignment, entry and corrections

- Chapter id `soft-labels`, tier `full`, parent `part5`, needs `softmax` and `entropy` (`src/graph.ts`). Title "Soft labels". Question "What does a teacher know beyond the right answer?" Gist "Its probabilities tell the student which wrong answers resemble the right one." Treat "resemble" as the teacher's assessment, which may be wrong.
- Anchor. It covers the core of `t-squared`, `decoupled` and `families`, which keep their pages (`book/chapter-plans/soft-labels.md`, "How the book is organised"). Feature alignment belongs to `fitnets`, changing candidate lists to `affinity`, softmax calculus to `softmax`, temperature in contrastive losses to `temperature`.

**Entry.**

- **Essence.** A teacher distribution specifies a logit difference for every pair of classes through $\log(p_i/p_j)=(v_i-v_j)/T$. Matching those probabilities determines the student's logits up to a common additive constant when both use the same temperature.
- **Question.** Two teachers predict the same class with the same confidence. What can a student learn from the probabilities they assign to the other classes?
- **Main result.** $C$ aligned classes, finite logits $v$ (teacher) and $z$ (student), $T>0$, $p=\mathrm{softmax}(v/T)$, $q=\mathrm{softmax}(z/T)$. Then $H(p,q)=H(p)+D_{\rm KL}(p\Vert q)$, minimised over unrestricted $z$ exactly when $z-v$ is constant. For fixed $v,z$,
$$T^2D_{\rm KL}(p\Vert q)\longrightarrow\frac{\lVert\tilde z-\tilde v\rVert^2}{2C}\qquad(T\to\infty),$$
where a tilde subtracts the vector's mean.

**Corrections and sharpenings of the old plan entry.**

1. The limit has a shorter and stronger proof than "expand each softmax around uniform". An exact integral identity holds at every $T$, and gives a two-sided bound (Theorem 3).
2. The characterisation "optimum iff logit differences agree" is for the soft term alone. With a labelled term the optimum moves away from the teacher (Theorem 4).
3. History: regression on **logits** is explicit in Ba and Caruana (2014). Hinton et al. attribute it to their reference [1], Bucila et al. 2006 ([Hinton, p. 2](https://arxiv.org/pdf/1503.02531)). A text search of the 2006 PDF finds no mention of logits. Say "Ba and Caruana regressed logits", and do not say the 2006 paper did.
4. The MNIST counts and the DKD decomposition are verified (sections 6 and 5).
5. The old plan's Bishop and Murphy pages are PDF pages. Printed: Bishop pp. 209-210, Murphy pp. 54-55 and 352.

**Notation.** `book/notation.md` fixes $T$ for distillation temperature and natural $\log$. Use $v,z,p,q$ as above, $y$ for the labelled class (Zhao et al. write $t$), $q^{(1)}=\mathrm{softmax}(z)$, $\lambda\ge0$ for the labelled-loss weight. The old chapter writes $\alpha,\beta$ for soft and hard weights. Those letters mean something else in DKD, so keep $\alpha,\beta$ for DKD only.

## 1. Introduction and history of model compression

**Frame for the writer** (professor voice). A classifier trained with labels receives one class per example. A trained model returns a distribution over all $C$ classes. The second object carries $C-1$ free real numbers per input, the first carries an index in $\{1,\dots,C\}$. The technical problem is cost: the model that estimates the distribution well may be an ensemble or a large regularised network, too expensive to deploy. Compression replaces it by a smaller function fitted to its outputs, on the training inputs or on unlabelled ones. The questions are which output to fit (decision, probabilities, logits), by which loss, and what the fitted student then inherits.

> **Core statement.** A teacher's softened probabilities are its pairwise logit gaps divided by $T$. Cross-entropy against them asks the student for exactly those gaps, and at high temperature, after multiplication by $T^2$, it becomes squared error between centred logits.

**Dated history.**

- 1996. Precursors that fit one model to another: Breiman and Shang, "born again trees"; Craven and Shavlik (extracting trees from networks). Not opened. Both are cited as predecessors by [Menon et al., p. 1](https://arxiv.org/pdf/2005.10419) and [Phuong and Lampert, p. 1](https://proceedings.mlr.press/v97/phuong19a/phuong19a.pdf). Do not write "first" about anything later.
- 2006, KDD. Bucila, Caruana and Niculescu-Mizil, "Model compression" ([pdf](https://www.cs.cornell.edu/~caruana/compression.kdd06.pdf)). A large ensemble built by ensemble selection labels a large pseudo-data set, and a single neural net is trained on it. Without unlabelled data they generate it with MUNGE, which perturbs values between nearest neighbours (pp. 1-3). Eight binary problems, 4,000 original training points each. Average RMSE: mimic net 0.264, target ensemble 0.263, best net trained on the original data 0.282, best single library model 0.274 (p. 5, Table 2). Time to classify 10,000 cases: 5.62 s against 5,396 s for the ensemble (p. 6, Table 3).
- 2013-2014, NIPS 2014. Ba and Caruana, "Do deep nets really need to be deep?" ([arXiv 1312.6184](https://arxiv.org/pdf/1312.6184)). Shallow nets fit the teacher's logits by squared error, $\frac1{2N}\sum_n\lVert g(x_n)-v_n\rVert^2$ (p. 3, Eq. 1, where the paper calls $N$ "$T$"). Their argument: a probability near $10^{-9}$ barely affects cross-entropy, while its logit is an ordinary number to regress on (p. 2). TIMIT phone error: an 8,000-unit shallow net 23.1% on labels, 21.6% mimicking an ensemble of nine CNNs (18.5%); the three-hidden-layer net on labels 21.9% (p. 5, Table 1).
- 2014, Interspeech. Li et al. match class probabilities at $T=1$ on a large unlabelled set and recover 28% of the error gap between small and large acoustic models. Not opened; reported by [Hinton, p. 5](https://arxiv.org/pdf/1503.02531).
- 2014 (NIPS workshop), March 2015 (arXiv). Hinton, Vinyals and Dean, "Distilling the knowledge in a neural network" ([arXiv 1503.02531](https://arxiv.org/pdf/1503.02531)). Raise the softmax temperature of both networks, combine with the labelled loss, multiply the soft term by $T^2$, and derive logit matching as the high-temperature case (pp. 2-3). The 2014 workshop date is from [Phuong, p. 1](https://proceedings.mlr.press/v97/phuong19a/phuong19a.pdf), which cites "Hinton et al. (2014)". The workshop version was not opened.
- 2019. Müller, Kornblith and Hinton: label-smoothed teachers distil poorly ([arXiv 1906.02629](https://arxiv.org/pdf/1906.02629)). Phuong and Lampert: exact results for linear students. Cho and Hariharan: more accurate teachers need not give better students ([arXiv 1910.01348](https://arxiv.org/pdf/1910.01348)).
- 2020. Menon et al.: the teacher as an estimate of class probabilities ([arXiv 2005.10419](https://arxiv.org/pdf/2005.10419)).
- 2021, NeurIPS. Stanton et al.: students often fail to reproduce teachers ([arXiv 2106.05945](https://arxiv.org/pdf/2106.05945)).
- 2022. Zhao et al., decoupled knowledge distillation ([arXiv 2203.08679](https://arxiv.org/pdf/2203.08679)).

The word "temperature" comes from the Boltzmann distribution of statistical physics (Murphy, *Probabilistic Machine Learning: An Introduction*, p. 55 footnote 8; `.sources/text/pml-book.txt`, PDF p. 85). Murphy states distillation at pp. 649-650, Eq. 19.45 (PDF pp. 679-680), with both distributions at temperature $\tau$ and without a $T^2$ factor. `softmax` owns the older history.

## 2. Log odds under a change of temperature

**Definitions.** For $a\in\mathbb R^C$, $\mathrm{softmax}(a)_i=e^{a_i}/\sum_je^{a_j}$. The teacher and student must index the same classes in the same order. Temperature divides logits: $p=\mathrm{softmax}(v/T)$ ([Hinton, p. 2, Eq. 1](https://arxiv.org/pdf/1503.02531)).

**Theorem 1 (log odds).** (a) $\log(p_i/p_j)=(v_i-v_j)/T$. (b) $\mathrm{softmax}(z/T)=p$ iff $z-v=c\mathbf 1$ for some $c\in\mathbb R$. (c) As $T\to\infty$, $p\to\mathbf 1/C$. As $T\to0^+$, $p$ tends to the uniform distribution on $\arg\max_iv_i$.

*Proof.* (a) The normaliser cancels in the ratio. (b) If $q=p$ then by (a) $z_i-z_j=v_i-v_j$ for all $i,j$, so $z-v$ is constant. Conversely $e^{c/T}$ cancels. (c) Each exponential tends to 1 in the first case. In the second, divide numerator and denominator by $e^{\max v/T}$. $\square$

Separate three things here: temperature preserves the order of the classes, shrinks every log odds by $1/T$, and does **not** act monotonically on absolute probability gaps.

**Worked example** (ours; same vectors as the old chapter). Teachers A $v=(5,2,0)$ and B $v=(5,0,2)$. Hard labels are identical (class 1).

| $T$ | $p$ for A | mass off class 1 | $p_2-p_3$ | $p_1/p_2$ | $p_2/p_3$ | $H(p)$ |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | (0.9465, 0.0471, 0.0064) | 0.054 | 0.041 | 20.09 | 7.39 | 0.228 |
| 2 | (0.7662, 0.1710, 0.0629) | 0.234 | 0.108 | 4.48 | 2.72 | 0.680 |
| 4 | (0.5685, 0.2686, 0.1629) | 0.431 | 0.106 | 2.12 | 1.65 | 0.970 |
| 8 | (0.4499, 0.3092, 0.2408) | 0.550 | 0.068 | 1.46 | 1.28 | 1.065 |
| 20 | (0.3789, 0.3261, 0.2951) | 0.621 | 0.031 | 1.16 | 1.11 | 1.093 |
| 100 | (0.3423, 0.3322, 0.3256) | 0.658 | 0.007 | 1.03 | 1.02 | 1.098 |

B swaps the last two entries. At every $T$ both give class 1 the same probability, and the odds of class 2 against class 3 are $e^{2/T}$ for A and $e^{-2/T}$ for B. The gap $p_2-p_3$ rises and then falls, while the ratio falls monotonically to 1. $\log3=1.0986$ is the limit of $H(p)$. Between the teachers, $D_{\rm KL}(p_A\Vert p_B)$ is 0.081 at $T=1$ and 0.053 at $T=4$.

**Why not the two obvious targets** (the designs a student proposes first). The teacher's top class discards everything in the table except the column header. The probabilities at $T=1$ keep it, but put $0.006$ on class 3, so the class contributes little to the loss: Hinton et al. make this point with probabilities $10^{-6}$ and $10^{-9}$ on MNIST ([p. 2](https://arxiv.org/pdf/1503.02531)). A very large $T$ removes the information in the limit, at the rate shown in section 4. The useful temperature is chosen by experiment (section 6).

## 3. Cross-entropy with a fixed teacher

**Definitions.** $H(p)=-\sum_ip_i\log p_i$, $H(p,q)=-\sum_ip_i\log q_i$, $D_{\rm KL}(p\Vert q)=\sum_ip_i\log(p_i/q_i)$. Finite logits give $p_i,q_i>0$. `cross-entropy` and `kl` own the general facts (the cross-entropy loss and its softmax derivative: Bishop, Eqs. 4.104-4.108, pp. 209-210; Murphy, pp. 352 ff.).

**Theorem 2.** With $p$ fixed, $\ell(z)=H(p,\mathrm{softmax}(z/T))$ satisfies:
(a) $\ell(z)=H(p)+D_{\rm KL}(p\Vert q)$;
(b) $\ell(z)\ge H(p)$, with equality iff $z\in v+\mathbb R\mathbf 1$;
(c) $\nabla\ell=(q-p)/T$ and $\nabla^2\ell=(\mathrm{diag}\,q-qq^\top)/T^2\succeq0$, with null space $\mathbb R\mathbf 1$.

*Proof.* (a) Add and subtract $\sum p_i\log p_i$. (b) $-D_{\rm KL}=\sum p_i\log(q_i/p_i)\le\log\sum q_i=0$ by Jensen, with equality iff $q_i/p_i$ is constant, hence $q=p$; apply Theorem 1(b). (c) $\ell(z)=-p^\top z/T+\log\sum_je^{z_j/T}$. Differentiate twice. The quadratic form is the variance of $d_I$ with $I\sim q$, divided by $T^2$, zero only for constant $d$. $\square$

Three consequences to state. The minimal loss is $H(p)$, not zero. The optimal set does not depend on $T$: an exact match at one temperature is an exact match at all. A restricted student minimises the same divergence over its own family, where the choice of $T$ **does** matter, because $T$ changes which errors are expensive.

**What a restricted student loses** (ours). Suppose the student cannot separate classes 2 and 3: $z=(a,b,b)$. Using the split of Theorem 5 with $y=1$, the binary term can be driven to zero, and the conditional distribution on $\{2,3\}$ is forced to be uniform. So the optimum is $q=(p_1,\tfrac{1-p_1}2,\tfrac{1-p_1}2)$ with residual $(1-p_1)\,D_{\rm KL}(r\Vert\mathrm{unif})$, $r$ the teacher's conditional distribution on $\{2,3\}$. Teachers A and B produce the **same** optimal student.

| $T$ | optimal $q$ | $r$ for A | $D_{\rm KL}(r\Vert u)$ | weight $1-p_1$ | residual |
| --- | --- | --- | --- | --- | --- |
| 1 | (0.947, 0.027, 0.027) | (0.881, 0.119) | 0.328 | 0.054 | 0.0175 |
| 4 | (0.569, 0.216, 0.216) | (0.623, 0.377) | 0.030 | 0.431 | 0.0131 |

**Worked loss** (ours). $v=(5,2,0)$, $z=(3,1,0)$, $T=4$: $q=(0.4810,0.2918,0.2272)$, $H(p,q)=0.9883$, $H(p)=0.9697$, $D_{\rm KL}=0.0186$, $T^2D_{\rm KL}=0.297$.

**Why probabilities can help statistically** (Menon et al.; candidate for this section or section 6). Let $p^*(x)=P(y\mid x)$, fix a predictor $f$, and compare on $N$ iid inputs the labelled risk $\hat R=\frac1N\sum_n\ell(y_n,f(x_n))$ with $\hat R^*=\frac1N\sum_n\mathbb E_{y\sim p^*(x_n)}\ell(y,f(x_n))$.

**Proposition (variance of Bayes targets).** Both are unbiased for $R(f)$, and $\mathrm{Var}(\hat R)-\mathrm{Var}(\hat R^*)=\frac1N\mathbb E_x\big[\mathrm{Var}(\ell(y,f(x))\mid x)\big]\ge0$.

*Proof.* The tower property gives unbiasedness. The law of total variance applied to $\ell(y,f(x))$, then division by $N$. $\square$ ([Menon, p. 5, Lemma 1](https://arxiv.org/pdf/2005.10419), proved there by Jensen.) Equality iff the loss is almost surely constant on the support of $p^*(x)$.

Conditions to print beside it: $p^*$ is the true conditional, not a teacher's estimate, and $f$ is fixed before the sample. With an imperfect teacher there is a bias. Menon et al. bound $\mathbb E(\tilde R-R)^2$ for bounded loss by $\frac1N\mathrm{Var}(p_t(x)^\top\ell(f(x)))+C\,\mathbb E\lVert p_t(x)-p^*(x)\rVert_2^2$ (p. 7, Proposition 3, Eq. 9; the constant $C$ depends on the loss bound). The first term is variance, the second the squared error of the teacher's probabilities. So teacher accuracy is not the criterion; the quality of its probability estimates is (pp. 2, 8).

**A linear student** (appendix or one paragraph). For binary linear teacher and student, zero initialisation, gradient flow on the soft cross-entropy and inputs with a density: with $n\ge d$ points the student recovers the teacher's weight vector exactly; with $n<d$ it converges to the projection of that vector on the span of the data ([Phuong and Lampert, pp. 3-4, Theorem 1](https://proceedings.mlr.press/v97/phuong19a/phuong19a.pdf)).

## 4. Gradient scaling and centred logit regression

Write $\Delta=z-v$ and $H(a)=\mathrm{diag}(u)-uu^\top$ with $u=\mathrm{softmax}(a)$. So $d^\top H(a)d=\mathrm{Var}_{i\sim u}(d_i)$. For a vector $a$ let $\mathrm{rg}(a)=\max a-\min a$.

**Theorem 3 (every temperature, then the limit)** (ours, a Taylor remainder; no published statement of the two-sided bound was found in the sources opened here, and the search was not exhaustive). For all $T>0$:

(a) $\displaystyle T^2D_{\rm KL}(p\Vert q)=\int_0^1(1-s)\,\Delta^\top H\big((v+s\Delta)/T\big)\Delta\,ds$;

(b) $\displaystyle T(q-p)=\int_0^1H\big((v+s\Delta)/T\big)\Delta\,ds$;

(c) with $M=\max\{\mathrm{rg}(v),\mathrm{rg}(z)\}$,
$$e^{-M/T}\frac{\lVert\tilde\Delta\rVert^2}{2C}\le T^2D_{\rm KL}(p\Vert q)\le e^{M/T}\frac{\lVert\tilde\Delta\rVert^2}{2C};$$

(d) hence $T^2D_{\rm KL}\to\lVert\tilde z-\tilde v\rVert^2/(2C)$ and $T(q-p)\to\tilde\Delta/C$, with error $O(1/T)$;

(e) uniformly in $T$: $T^2D_{\rm KL}\le\mathrm{rg}(\Delta)^2/8$ and $T\,\lvert q_i-p_i\rvert\le\mathrm{rg}(\Delta)/4$.

*Proof.* Let $A(a)=\log\sum e^{a_j}$, so $\nabla A=\mathrm{softmax}$, $\nabla^2A=H$. Direct substitution gives $D_{\rm KL}(p\Vert q)=A(z/T)-A(v/T)-p^\top(z-v)/T$. Taylor's formula with integral remainder along $(v+s\Delta)/T$ gives (a). The fundamental theorem applied to $\nabla A$ gives (b). For (c), put $a=(v+s\Delta)/T$. The range is convex, so $\mathrm{rg}(a)\le M/T$, and every $u_i$ lies in $[e^{-M/T}/C,\ e^{M/T}/C]$. Since $\mathrm{Var}_u(\Delta)=\min_c\sum_iu_i(\Delta_i-c)^2$, it lies between $e^{-M/T}$ and $e^{M/T}$ times the uniform variance $\lVert\tilde\Delta\rVert^2/C$. Integrate with $\int_0^1(1-s)ds=\tfrac12$. (d) follows from (c), and for the gradient from $u\to\mathbf 1/C$ uniformly in $s$, with $H(0)\Delta=\tilde\Delta/C$. (e): a variable in an interval of length $\mathrm{rg}(\Delta)$ has variance at most $\mathrm{rg}(\Delta)^2/4$; component $i$ of $H\Delta$ is $\mathrm{Cov}_u(1\{I=i\},\Delta_I)$, bounded by $\tfrac12\cdot\mathrm{rg}(\Delta)/2$. $\square$

State the conditions beside the limit: $C$ fixed, $v$ and $z$ fixed (or uniformly bounded in range) as $T\to\infty$. "High temperature" means $T$ large against the **logit ranges** $M$, which are shift-invariant.

**Published form.** Hinton et al. write $\partial C/\partial z_i=(q_i-p_i)/T$, linearise each softmax, zero-mean both logit vectors and obtain $(z_i-v_i)/(NT^2)$, $N$ classes: in the limit distillation is minimising $\frac12(z_i-v_i)^2$ ([p. 3, Eqs. 2-4](https://arxiv.org/pdf/1503.02531)). At lower temperatures the loss pays much less attention to logits far below the mean; they say this may help if those logits are noise or hurt if they are informative, and call it empirical (p. 3).

**The labelled term.** The student objective is
$$L(z)=T^2H(p,q)+\lambda\big(-\log q^{(1)}_y\big),\qquad\nabla L=T(q-p)+\lambda\,(q^{(1)}-e_y).$$
Hinton et al. use a weighted average, the soft term at the teacher's $T$, the labelled term from the same logits at $T=1$; a considerably lower weight on the labelled term generally worked best; deploy at $T=1$ ([p. 3](https://arxiv.org/pdf/1503.02531)). Since the raw soft gradient is $O(1/T^2)$ and the labelled gradient does not depend on $T$, without the factor $T^2$ the **teacher's** signal would vanish relative to the label's as $T$ grows. The factor keeps the relative contributions roughly unchanged when $T$ is tuned (p. 3). It fixes the order in $T$. It does not equalise gradient norms on a given example, and at finite $T$ the scaled gradient still varies.

**Theorem 4 (the combined optimum)** (ours). For $\lambda\ge0$, $L$ is convex, has a minimiser, and the minimiser is unique up to a constant shift. If $T=1$ it is $q=(p+\lambda e_y)/(1+\lambda)$. For $\lambda>0$ the teacher's logits are never optimal.

*Proof.* Both terms are convex by Theorem 2(c). $p$ has full support, so the soft term tends to infinity as any logit difference does; hence on $\{\sum z_i=0\}$ the objective is coercive, and the soft Hessian is positive definite there. At $T=1$ the sum is $(1+\lambda)H\big((p+\lambda e_y)/(1+\lambda),q\big)$; apply Theorem 2(b). At $z=v$ the gradient is $\lambda(\mathrm{softmax}(v)-e_y)\ne0$. $\square$

**A wrong teacher** (ours, solved by gradient descent). $v=(5,2,0)$, true label $y=3$.

| $T$ | $\lambda$ | student probabilities at $T=1$ | predicted class |
| --- | --- | --- | --- |
| 1 | 1 | (0.473, 0.024, 0.503) | 3 (label) |
| 1 | 0.1 | (0.861, 0.043, 0.097) | 1 (teacher) |
| 4 | 1 | (0.627, 0.082, 0.291) | 1 (teacher) |
| 4 | 0.1 | (0.933, 0.054, 0.013) | 1 (teacher) |

At $T=1$, $\lambda=1$ gives the label at least probability $\tfrac12$. At $T=4$ the same nominal weights leave the teacher's class on top, because of the $T^2$ factor. This is one example; it shows that $\lambda$ and $T$ must be tuned together. With $y=2$, $T=1$, $\lambda=1$ the result is $(0.473,0.524,0.003)$, the average of $p$ and $e_2$.

**Neighbour.** `t-squared` owns the rate table for $v=(2,0,-2)$, $z=(1,-1,0)$. Its values agree with Theorem 3: scaled gradient norm 0.306, 0.551, 0.760, 0.803 at $T=1,2,8,32$, limit $\sqrt6/3=0.816$; $T^2D_{\rm KL}$ is 0.217, 0.550, 0.904, 0.978, limit 1. Link, do not repeat. The finite-temperature table for this chapter is in the appendix.

## 5. Conditional distributions over incorrect classes

For label $y$ put $b^p=(p_y,1-p_y)$ and, for $i\ne y$, $r_i=p_i/(1-p_y)$. Define $b^q,s$ from $q$ alike. $r$ is the softmax of the logits with entry $y$ removed, at the same $T$, and has the same odds $r_i/r_j=p_i/p_j$. Need $C\ge2$; for $C=2$ the conditional term is zero.

**Theorem 5 (chain rule).**
$$D_{\rm KL}(p\Vert q)=D_{\rm KL}(b^p\Vert b^q)+(1-p_y)\,D_{\rm KL}(r\Vert s).$$

*Proof.* For $i\ne y$, $\log\frac{p_i}{q_i}=\log\frac{1-p_y}{1-q_y}+\log\frac{r_i}{s_i}$. Multiply by $p_i=(1-p_y)r_i$ and sum over $i\ne y$; $\sum r_i=1$. Add the term $i=y$. $\square$

Verified against [Zhao et al., p. 3, Eqs. 3-6, and p. 11](https://arxiv.org/pdf/2203.08679): they name the terms TCKD (binary) and NCKD (conditional), $\mathrm{KD}=\mathrm{TCKD}+(1-p^{T}_t)\mathrm{NCKD}$. Their derivation omits the temperature "without loss of generality" (p. 3, footnote 2); it holds for any $p,q$ with full support. The identity is the chain rule of KL; present it as such and credit them with the use of it.

**Numbers** (ours), $v=(5,2,0)$, $z=(3,1,0)$, $T=4$, total 0.01858 in both rows:

| label $y$ | binary term | weight $1-p_y$ | conditional term | sum |
| --- | --- | --- | --- | --- |
| 1 | 0.01535 | 0.431 | 0.00748 | 0.01858 |
| 2 | 0.00132 | 0.731 | 0.02359 | 0.01858 |

**Decoupled distillation.** Zhao et al. replace the two coefficients by constants: $\mathrm{DKD}=\alpha\,\mathrm{TCKD}+\beta\,\mathrm{NCKD}$ (p. 5, Eq. 7), used with the labelled cross-entropy. Their pseudo-code computes both at temperature $T$ and multiplies by $T^2$ (p. 5, Algorithm 1); its comment line for ordinary KD, `(tckd + pnt_tea*nckd) * T**2`, matches Theorem 5. Their claim is that a confident teacher suppresses the conditional term, and that confident examples are the more valuable ones (pp. 2, 4-5). The first half is the identity. The second is an empirical hypothesis.

To note: with $\alpha,\beta>0$ and no labelled term, DKD still vanishes exactly at $q=p$ (both terms zero). It changes how a student that **cannot** reach $q=p$, or that also has a labelled loss, trades one error against another. With $\beta=0$ the wrong classes are unconstrained; with $\alpha=0$ the label's probability is. Label smoothing is the contrasting target: its conditional distribution over wrong classes is uniform for every input (target $(1-\epsilon)e_y+\epsilon\mathbf 1/C$; [Müller, p. 2](https://arxiv.org/pdf/1906.02629), who write $\alpha$ for $\epsilon$).

**Proposition (convexity of DKD)** (ours; appendix). As a function of $z$, with $T=1$ and $C\ge3$, DKD is convex on $\mathbb R^C$ iff $\beta\ge\alpha(1-p_y)$ ($\alpha,\beta\ge0$).

*Proof.* Let $a=z_y-\log\sum_{j\ne y}e^{z_j}$, so $q_y=1/(1+e^{-a})$. Let $M_s$ be the covariance matrix $\mathrm{diag}\,s-ss^\top$ on the coordinates $j\ne y$, padded with zero at $y$. The binary term has derivative $q_y-p_y$ and second derivative $q_y(1-q_y)$ in $a$, and $\nabla^2a=-M_s$. The conditional term has Hessian $M_s$. With $g=\nabla a$,
$$\nabla^2\mathrm{DKD}=\alpha\,q_y(1-q_y)\,gg^\top+\big(\beta-\alpha(q_y-p_y)\big)M_s.$$
Sufficiency is clear since $q_y-p_y<1-p_y$. For necessity take $d$ with $g^\top d=0$ and $d^\top M_sd>0$ (possible as $C\ge3$), and let $q_y\to1$. $\square$

The classical weight $\beta=\alpha(1-p_y)$ sits on the boundary, as it must, since KL is convex. $\alpha=1$, $\beta\ge1$ (the paper's settings) is convex in the logits. Convexity in logits says nothing about convexity in network weights.

**The paper's evidence** (CIFAR-100 "validation" set = the 10,000 held-out images, p. 5).

- Ablation, ResNet32x4 to ResNet8x4, all weights 1: no distillation 72.50, both terms 73.63, TCKD alone 68.63, NCKD alone 74.26 (p. 4, Table 1). WRN-40-2 to WRN-16-2: 73.26, 74.96, 70.96, 74.76, so "NCKD alone beats KD" is not universal. Note that NCKD alone runs at weight 1, larger than its weight $1-p_y$ inside KD.
- TCKD helps more when data are harder: with AutoAugment +1.51 and +0.85 points (p. 4, Table 2), with 30% symmetric label noise +0.64 (Table 3), ImageNet +0.32 (Table 4).
- NCKD on the more confident half 74.23, on the less confident half 73.96 (p. 5, Table 5). A gap of 0.27 on one pair.
- Same pair: ordinary weight 73.63; $\beta=1,2,4,8,10$ give 74.79, 75.44, 75.94, 76.32, 76.18 with $\alpha=1$. With $\beta=8$, $\alpha=0,0.2,0.5,1,2,4$ give 75.30, 75.64, 76.12, 76.32, 76.11, 75.42 (p. 6).
- CIFAR-100, DKD against KD: gains of 1.03 to 3.00 points over 11 teacher-student pairs, means of 5 trials, no dispersion reported (pp. 6-7, Tables 6-7). Against the feature method ReviewKD, DKD is ahead on 4 of 6 same-family pairs and 1 of 5 cross-family pairs.
- ImageNet top-1 (3 trials): ResNet-34 to ResNet-18, scratch 69.75, KD as published 70.66, KD re-run 71.03, DKD 71.70. ResNet-50 to MobileNet-V1: 68.87, 68.58, 70.50, 72.05 (p. 7, Tables 8-9). The two KD rows differ by up to 1.9 points, so implementation matters as much as the method.
- Cost: $\beta$ is set per teacher between 2 and 8 (p. 12, Table A.2), guided by the logit gap, and the sweep that motivates the guide reports accuracy on the same held-out set (p. 12, Table A.1). Settings: CIFAR-100 $T=4$, $\alpha=1$, 240 epochs; ImageNet $T=1$, $\alpha=0.5$ (p. 11). These are reported accuracies after tuning, not a clean test.

## 6. Evidence and limits of soft targets

**MNIST, verified** ([Hinton, pp. 3-4](https://arxiv.org/pdf/1503.02531)). Large net: two hidden layers of 1200 ReLU, dropout, weight constraints, inputs jittered by up to 2 pixels, 67 test errors. Small net: two layers of 800, no regularisation, 146. The same small net "regularized solely by adding the additional task of matching the soft targets" at $T=20$: **74**. The transfer set contains no translations.

Read it exactly. The 146 and 74 compare the small net without and with the auxiliary soft task, so the old plan sentence is correct. Not reported: loss weights, repeated seeds, or the small net with dropout or jitter instead of soft targets. So the experiment does not show that soft targets beat ordinary regularisation. On 10,000 test images a binomial standard deviation near 70 errors is about 8 (ours, a rough guide), so 146 against 74 is large and 74 against 67 is not resolved. Müller, Kornblith and Hinton report a replication: teacher 0.67%, student 0.74%; with label smoothing in place of dropout the teacher improves to 0.59% and the student worsens to 0.91% ([p. 6](https://arxiv.org/pdf/1906.02629)). It is from an overlapping group, not independent.

**Other experiments in the same paper.**

- With 300 or more units per hidden layer, temperatures above 8 behave similarly; with 30 units, 2.5 to 4 is significantly better (p. 4). No table.
- Digit 3 omitted from the transfer set: 206 errors, 133 of them on the 1,010 threes; after raising the bias of class 3 by 3.5, chosen on the **test** set, 109 errors, 14 on threes (p. 4).
- Speech: baseline frame accuracy 58.9% and word error 10.9%; ensemble of 10, 61.1% and 10.7%; distilled single model 60.8% and 10.7%. $T=2$ chosen from 1, 2, 5, 10; labelled weight 0.5 (p. 5, Table 1).
- Speech with 3% of the data: labels 44.5% test frame accuracy (early stopped), soft targets from the full-data model 57.0%, full data with labels 58.9% (pp. 7-8, Table 5).

**Which teacher.**

- Label smoothing. CIFAR-100, ResNet-56, classes beaver, dolphin, otter: smoothing collapses each class to a tight cluster, erasing which examples lie nearer which other class ([Müller, pp. 2-3, Figure 1](https://arxiv.org/pdf/1906.02629)). ResNet-56 to AlexNet on CIFAR-10: smoothing raises teacher accuracy up to factor 0.6 but those teachers give students no better, sometimes worse, than smoothing the student directly, while temperature-scaled hard-target teachers beat it (pp. 6-7, Figure 5; distillation there ignores true labels). Their account: the logits lose information about resemblances (pp. 7-8). The mutual-information estimate supporting it is a Gaussian approximation on two classes.
- Accuracy is the wrong criterion. CIFAR-100, student ResNet-8, teachers ResNet-8 to 56: teacher accuracy rises with depth, student accuracy peaks at depth 14 and then falls, following the teacher's log loss ([Menon, p. 2, Figure 1](https://arxiv.org/pdf/2005.10419)). Values are only readable from the plot.
- Capacity. ImageNet, ResNet-18 student, top-1 **error** from scratch 30.24; KD from ResNet-18, 34, 50 teachers 30.57, 30.79, 30.95, all worse; stopping the teacher early gives 29.01, 29.16, 29.35 ([Cho and Hariharan, p. 5, Table 3; p. 6, Table 8](https://arxiv.org/pdf/1910.01348)). Their diagnosis is mismatched capacity, with $T=4$ (p. 7). DKD's tables show KD above scratch on ResNet-34 to ResNet-18 under other settings ($T=1$). Report both; protocols differ.
- CIFAR-100, WRN-16-2 student: KD gives 75.37, 74.92, 75.79, 75.04 from teachers at 75.45, 75.61, 77.51, 78.60 ([Zhao, p. 8, Table 11](https://arxiv.org/pdf/2203.08679)).

**Does the student reproduce the teacher?** Theorem 2 says where the minimum is, not that training reaches it. Stanton et al. distinguish fidelity (agreement with the teacher) from generalisation (accuracy) and use no labels in the student loss ([pp. 1-3](https://arxiv.org/pdf/2106.05945)). CIFAR-100: adding GAN images to the distillation set raises test agreement while self-distilled accuracy falls (p. 2, Figure 1, 3 trials). On the training data itself, with combined heavy augmentation, ResNet-56 self-distillation agrees on about 60% (p. 8). ResNet-20 with LayerNorm: 78.95% train agreement after 300 epochs, 83.3% after 5,000 (p. 9). Initialising near the teacher's weights restores agreement, so they blame optimisation (pp. 9-10).

**What confidence suppresses** (the question the old plan asks). By Theorem 5 the conditional distribution is weighted by $1-p_y$; at $T=1$ teacher A has $1-p_1=0.054$, at $T=4$, 0.431. Raising $T$ raises the weight and flattens $r$ at once (table of section 3: $D_{\rm KL}(r\Vert u)$ falls from 0.328 to 0.030).

**Limits and open questions.**

- A confident error is a target like any other. A labelled term offsets it only where labels exist, and Theorem 4's example shows the offset can be too small.
- The wrong-class probabilities are the teacher's estimates. Nothing in Theorems 1-3 says they describe similarity or $P(y\mid x)$.
- Classes must be aligned and fixed. CLIP's batch candidates are `affinity`'s problem.
- Why it helps has no single answer: variance reduction (Menon), data geometry and optimisation bias for linear models (Phuong), example weighting and class similarity (Zhao; Menon p. 4 cites others). Present as partial accounts.

## Variants and alternatives

| Target | Loss | Determines of the student | Extra choices | When, on what evidence |
| --- | --- | --- | --- | --- |
| Teacher's top class | cross-entropy, one-hot | only the decision | none | Only decisions available. `deit` reports a case where hard beat soft; link |
| Probabilities at $T=1$ | cross-entropy | all gaps | none | Li et al. 2014 (via Hinton p. 5) |
| Softened probabilities | $T^2H(p,q)$ | all gaps, weighted by $T$ | $T$, $\lambda$ | $T$ 2.5-4 for very small MNIST students, above 8 similar for large ones (Hinton p. 4). One dataset |
| Logits | squared error | the logits including the shift | none | TIMIT, CIFAR-10, preferred there to KL (Ba-Caruana p. 3) |
| Centred logits | $\lVert\tilde z-\tilde v\rVert^2/2C$ | all gaps, equal weight | none | Theorem 3 limit |
| Label vs rest and conditional | $\alpha$TCKD + $\beta$NCKD | all gaps if reachable | $T,\alpha,\beta$; labels needed | CIFAR-100, ImageNet after tuning (section 5) |
| Label smoothing (no teacher) | cross-entropy | nothing input-specific about wrong classes | $\epsilon$ | Baseline to beat (Müller p. 6) |

Raw logit regression fits a shift that softmax training of the teacher never determined: $[10,20,30]$ and $[-10,0,10]$ give identical probabilities, which Ba and Caruana read as the teacher modelling two cases differently (p. 2). The loss gives no constraint on that shift. Centring removes it.

**Outputs, features or relations** (core of `families`). Responses need aligned classes; features need paired rows and a width adapter; relations (Gram matrices, distances) need paired rows only. A response loss constrains only what the output head shows: if $H$ are features and $W$ the head, $(HR)(R^\top W)=HW$ for orthogonal $R$. Three-way taxonomy: Gou et al. [survey](https://arxiv.org/pdf/2006.05525), Figure 3, sections 2.1-2.3 (carried from `families.mdx`, not reopened). `families` owns the rotation example; `fitnets`, `relational`, `crd` own their losses.

**Ensemble targets.** Hinton et al. allow the arithmetic or geometric mean of the members' distributions (p. 2). Cross-entropy averaged over members equals cross-entropy against the arithmetic mean, by linearity in $p$ (ours).

## Check yourself (questions with answers)

1. Logits $(5,2,0)$ and $(105,102,100)$: do the targets differ? No, at any $T$. (old)
2. The student matches the teacher exactly: is the soft cross-entropy zero? No, it is $H(p)$. (old)
3. Does a higher temperature always make the wrong classes easier to learn? No: their mass grows and their ratios go to 1. (old)
4. New setting: a student must imitate the ensemble of A and B at $T=4$. Which $q$ minimises the average of the two cross-entropies, and which minimises the average of $D_{\rm KL}(q\Vert p_m)$? Arithmetic mean $(0.569,0.216,0.216)$; normalised geometric mean $\mathrm{softmax}((5,1,1)/4)=(0.576,0.212,0.212)$. Proof of the second: $\frac12\sum_m\sum_iq_i\log(q_i/p_{mi})=\sum_iq_i\log\big(q_i/\sqrt{p_{Ai}p_{Bi}}\big)$, a KL to the normalised geometric mean plus a constant.
5. Two classes: what does NCKD contribute? Nothing; each conditional is a point mass.
6. A student's logit range is 40 and $T=4$: may $T^2H(p,q)$ be read as logit regression? No; Theorem 3(c) gives only factors $e^{\pm10}$.

## Appendix material

**A. Expansion remainder.** Theorem 3(a) is the exact remainder. The next term, for fixed $v,z$ (ours, third central moment at uniform):
$$T^2D_{\rm KL}=\frac1C\sum_i\Big[\frac{\tilde\Delta_i^2}{2}+\frac1T\Big(\frac{\tilde v_i\tilde\Delta_i^2}{2}+\frac{\tilde\Delta_i^3}{6}\Big)\Big]+O(T^{-2}).$$
For $v=(2,0,-2)$, $z=(1,-1,0)$ the first two terms give 0.9167 at $T=8$ (exact 0.9038) and 0.99333 at $T=100$ (exact 0.99324). The error is generically of order $1/T$, not $1/T^2$.

**B. Finite-temperature gradient table** (ours): $v=(5,2,0)$, untrained student $z=0$.

| $T$ | $q-p$ | raw gradient $(q-p)/T$ | scaled $T(q-p)$ |
| --- | --- | --- | --- |
| 1 | (-0.6132, 0.2862, 0.3270) | (-0.6132, 0.2862, 0.3270) | (-0.613, 0.286, 0.327) |
| 2 | (-0.4328, 0.1624, 0.2704) | (-0.2164, 0.0812, 0.1352) | (-0.866, 0.325, 0.541) |
| 4 | (-0.2352, 0.0648, 0.1704) | (-0.0588, 0.0162, 0.0426) | (-0.941, 0.259, 0.682) |
| 10 | (-0.0927, 0.0177, 0.0749) | (-0.0093, 0.0018, 0.0075) | (-0.927, 0.177, 0.749) |
| 100 | (-0.0089, 0.0012, 0.0078) | (-0.00009, 0.00001, 0.00008) | (-0.894, 0.118, 0.776) |
| limit | 0 | 0 | (-0.889, 0.111, 0.778) |

The limit is $-\tilde v/3$ with $\tilde v=(2.667,-0.333,-2.333)$.

**C.** Convexity of DKD (section 5). **D.** Phuong-Lampert linear result (section 3).

## What must survive from the old chapter (`book/chapters/soft-labels.mdx`)

- Section ids: `winner` ("Two teachers, one answer"), `match` ("Match the whole distribution"), `mix` ("Keep the true label"). Titles should become technical, ids stay. New sections get new ids.
- Figure `figures/soft-labels/wrong-classes.svg` (ours, tracked) with caption naming `checks/soft-labels.py`. The check asserts the SVG byte for byte, the probabilities for $T=1,4$, mass 5% and 43%, gaps 0.041 and 0.106, $H+{\rm KL}$, and the limits. Extend it for new numbers; rerun with `--figures` only if the figure changes.
- Examples: teachers $(5,2,0)$ and $(5,0,2)$; MNIST 67, 146, 74 at $T=20$; the three `<details>` questions (items 1-3 above).
- Links: `#/kl`, `<Link id="t-squared" />`. Incoming: `affinity`, `families`, `decoupled`, `deit`, `fitnets`, `crd`.
- `book/exercises/soft-labels.yaml` has no entry for `soft-labels`. No browser test visits this chapter. `checks/browser.mjs` visits `#/t-squared` and asserts a 4-row table ending 0.803; do not move that table.
- `book/sources.json`: `kd` and `dkd` exist. Add entries for Bucila 2006, Ba-Caruana 2014, Müller 2019, Phuong-Lampert 2019, Cho-Hariharan 2019, Menon 2020, Stanton 2021 as cited, and list them under `"soft-labels"`.
- Old review `book/reviews/soft-labels.md` records the earlier pass and "0.9465 rounds to 0.946".

## Source figures (`public/figures/soft-labels/`)

Embed with `<figure><img src="figures/soft-labels/NAME.webp" .../>`. All are below 300 KB and were viewed at 390 px width. Licences are from the arXiv abstract pages or the paper. Record them in the review file. The repository is private; `docs/DECISIONS.md` requires a licence check before sharing.

1. `bucila-compression.webp`. Bucila et al., Figure 2 (p. 3). Caption: average RMSE over eight problems against the size of the pseudo-data set; MUNGE labels approach the ensemble (lowest dashed line). Lower is better. Licence: ACM copyright 2006, republication needs permission. **Unresolved.** Small axis text.
2. `dkd-decomposition.webp`. Zhao et al., Figure 1. Caption: one KL loss against its split into label-vs-rest and conditional terms; their $p^{\mathcal T}_t$ is our $p_y$. **CC BY 4.0.** `decoupled` already shows this figure (`figures/decoupled/fig1-dkd.webp`); use it here only if the split needs a picture.
3. `muller-clusters.webp`. Müller et al., Figure 1, CIFAR-100 row only, panels rearranged 2x2. Caption: penultimate activations for three classes without and with label smoothing; smoothing tightens the clusters. Note that the axis scales differ. Licence: arXiv non-exclusive distribution. **Unresolved.**
4. `muller-distillation.webp`. Müller et al., Figure 5. Caption: CIFAR-10, ResNet-56 teacher (top) and AlexNet students; temperature-scaled teachers (red) help, label-smoothed teachers (blue) do not. Horizontal axis is their equivalent smoothing $\gamma$, the mass on wrong classes rescaled by $C/(C-1)$. Same licence, **unresolved**.
5. `stanton-fidelity.webp`. Stanton et al., Figure 1, panels stacked. Caption: agreement and accuracy as GAN images are added; self-distillation (top), 3-network ensemble teacher (bottom); dashed line is teacher accuracy. Same licence, **unresolved**.
6. `menon-teacher-depth.webp`. Menon et al., Figure 1, panels stacked. Caption: teacher accuracy rises with depth while student accuracy and teacher log loss turn at depth 14. **CC BY-NC-SA 4.0.**

Priority: 3 or 4, 6, 5, then 1, 2.

## What could not be opened or verified

- Not opened: Breiman and Shang 1996; Craven and Shavlik 1996; Li et al. 2014; the 2014 workshop version of Hinton et al.; the Gou survey (carried from the old `families` chapter).
- Venues for Cho-Hariharan (ICCV 2019), Zhao (CVPR 2022) and Ba-Caruana (NIPS 2014) are not printed on the arXiv versions read (Ba-Caruana v7 is marked a NIPS 2014 draft). Check before stating them.
- The finite-temperature bound and the DKD convexity condition are ours and have no outside review. A reviewer should recheck both proofs.
- Hinton's MNIST loss weight and training details of the distilled net are not reported.
- Four figures have no confirmed reuse licence (1, 3, 4, 5).
