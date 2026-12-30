# Source pack: `logistic`

"Ours" marks a derivation or example made for this pack. The arguments are standard: check them, credit a published version where one is named, and present none as new. Page numbers are printed pages unless marked "PDF p.".

## 0. Assignment

- Chapter id `logistic`, tier **full** (3,000+ words of prose; all six depth moves). Title "Logistic regression". Question in `src/graph.ts`: "How can a linear score predict a binary probability?" Gist: "Pass the score through a sigmoid and fit it with Bernoulli negative log likelihood."
- `book/chapter-plans/logistic.md`: "Map a linear score to binary probability. SigLIP changes the example to a pair."
- Graph: needs `linear`, `mle`, `gradients`. Needed by `softmax`, `siglip`.

**The one question that can carry the chapter: when may the number that a linear classifier prints be read as a probability?**

**Order of ideas** (each answers the question the last one raised):
1. A yes/no target and a fitted line give "probabilities" of 1.4 and -0.2. What quantity of a probability can be linear? → log odds.
2. Why log odds and not another stretch of (0,1)? → it is what Bayes' rule produces; Gaussian classes with shared covariance make it exactly linear; converses fail. History: growth curve, probit, logit.
3. How to fit the weights? → Bernoulli likelihood. Why not squared error after the sigmoid? → vanishing push, non-convexity.
4. What is true at the optimum, and is there one? → **main result**: score equations, convexity, existence iff the classes overlap.
5. How to compute it → gradient descent, Newton = reweighted least squares.
6. What does the fit estimate when data are plentiful? → population minimiser, KL projection, proper scoring rules. So it is a probability exactly to the extent the log odds are linear.
7. Is it one in practice? → calibration; over-confidence when d/n is not small; deep networks; Platt and temperature scaling.
8. What do the coefficients say? → odds ratios, not risk ratios; non-collapsibility, confounding; intercept and class imbalance.
9. Rivals and limits: generative fit (Efron, Ng and Jordan), hinge, probit; where it goes next.

**Main result (candidate).** State as one theorem with three parts, for labels y_i in {0,1}, design matrix X (n×d, constant column included) of full column rank, L(w) = Σ_i [log(1+e^{s_i}) − y_i s_i], s_i = w^T x_i:
(a) L is strictly convex; ∇L = X^T(p−y), ∇²L = X^T diag(p_i(1−p_i)) X;
(b) a minimiser exists (then unique) iff no w ≠ 0 has (2y_i−1) w^T x_i ≥ 0 for all i;
(c) at it X^T p = X^T y: the fitted probabilities reproduce every feature-weighted count of the labels.
Then the population version (section 4) says what the fitted number means. Proofs in section 3.

## 1. Neighbours: link, do not re-derive

- `linear` (before): least squares, its gradient X^T(prediction − y), the right-angle residual. `gradients`, `mle`, `cross-entropy`, `kl`: chain rule, maximum likelihood, log loss, KL.
- `softmax` (next): K classes, softmax, gradient p − t, outer product, "with two labels you get σ(s_1−s_2)". Give only one forward sentence.
- `discriminative-generative`: Bayes' rule → two-class posterior = σ(log ratio), the fog example, pseudocode of both fits, the simulated race with repeated clues, Ng and Jordan's headline, the outlier-free framing. Here: give the Gaussian derivation and the Efron/Ng-Jordan *evidence*, and link for the framing.
- `gda` (short): one-dimensional terns/gulls border, shared variance → straight border, outlier remark. `naive-bayes`: counting weights, linear score.
- `svm`: margins, hinge loss; **that gradient descent on logistic loss on separable data turns towards the maximum-margin direction (Soudry et al. 2018)**; **the population minimiser of hinge loss** (sign of η−1/2, so no probability). Cite both in one sentence each and link.
- `ridge`, `lasso`: penalties. `generalisation`, `metrics`-type topics: held-out testing. `temperature`: the softmax temperature. `siglip`: sigmoid loss on image-text pairs with a bias. `reward-models`, `dpo`: logistic loss on a preference difference.

## 2. From the old chapter

Keep section ids `over`, `odds`, `loss`, `limits`, `reuse` (titles may change). `book/exercises/logistic.yaml` anchors a prediction prompt after `over`: "Add an evening with force 12 and a cancellation. Which fit changes its opinion about force 3, the line or the logistic curve?" (answer: the line; slope drops to about half). Recall items: `odds` ("one more unit multiplies the odds by e to the weight"), `loss` ("the push is predicted chance minus answer; watch p(1−p) cancel"). Keep the ferry example so both stay valid. No interactive figure. `checks/logistic.py` asserts that the two SVG path strings are in the chapter; keep the inline SVG verbatim from `book/chapters/logistic.mdx` (the writer may not open it, so tell the finisher), or have the finisher drop that assertion.

**Ferry data (all verified by computation).** Wind force 1..6; cancelled y = 0,0,1,0,1,1.
- Least squares line: −0.2 + 0.2·force; gives 0.6 at 4, 1.4 at 8, −0.2 at 0.
- Adding force 12 cancelled: the line becomes 0.147 + 0.0899·force; the logistic fit is (−4.250, 1.214), unchanged to 3 decimals, border still 3.50.
- Logistic fit: w = (−4.249, 1.214); score zero at force 3.5; e^{1.214} = 3.37. Fitted p = 0.046, 0.139, 0.353, 0.647, 0.861, 0.954 (forces 1..6). Sum p = 3.000 = number of cancellations; Σ force·p = 14.000 = sum of cancelled forces. This is part (c) made visible.
- Standard errors from the inverse Hessian: 3.39 (intercept), 0.91 (slope). Six points say very little.
- Table of pushes for a true "yes" (slope of loss in s): s = −6: p 0.002, log loss 6.00, slope −0.998, slope of (1−p)² −0.005. s = −2: 0.119, 2.13, −0.881, −0.185. s = 0: 0.5, 0.69, −0.5, −0.25. s = 2: 0.881, 0.13, −0.119, −0.025.
- Code point worth keeping: at s = −1000, `binary_cross_entropy_with_logits` gives 1000 while `-sigmoid(s).log()` gives inf. Pass logits to the loss.
- Swapping the labels at forces 3 and 4 makes the data separable at 3.5; summed log loss with s = k(force − 3.5) is 1.509, 0.737, 0.259, 0.036 for k = 1, 2, 4, 8 (ours).

Fix in the old text: it implies squared error gives wrong probabilities. After a sigmoid, squared error is still a proper scoring rule (section 4); its defects are the vanishing push and non-convexity. Also "pushes never exceed 1" is about the score; the push on a weight is (p−y)x.

## 3. Fitting

### 3.1 Model and likelihood
p = σ(s) = 1/(1+e^{−s}), s = w^T x, logit(p) = log(p/(1−p)) = s. σ' = p(1−p), σ(−s) = 1−σ(s). p(y|x) = p^y(1−p)^{1−y}. Per example loss ℓ = −y log p − (1−y) log(1−p) = log(1+e^{s}) − ys = log(1+e^{−ỹs}), ỹ = 2y−1. ∂ℓ/∂s = p − y, ∂²ℓ/∂s² = p(1−p) ∈ (0, 1/4] ([Bishop](https://www.microsoft.com/en-us/research/uploads/prod/2006/01/Bishop-Pattern-Recognition-and-Machine-Learning-2006.pdf) eqs. 4.87-4.91, p. 205-206, and 4.96-4.97, p. 207).

### 3.2 Proof of the main theorem (ours; standard)
(a) v^T ∇²L v = Σ p_i(1−p_i)(x_i^T v)² ≥ 0, zero only if Xv = 0, so v = 0 by full rank.
(b) Call b ≠ 0 a *separating direction* if ỹ_i b^T x_i ≥ 0 for all i. *Only if:* by full rank some inequality is strict. ℓ(ỹ(w + tb)^T x) is then non-increasing in t for every example and strictly decreasing for one, so L(w+tb) < L(w) for every w and t > 0: no w is a minimiser. *If:* suppose no separating direction. For every unit b, m(b) = max_i(−ỹ_i b^T x_i) > 0; m is continuous on the compact sphere, so m ≥ m_0 > 0. Since log(1+e^{z}) ≥ max(z,0), L(w) ≥ m_0‖w‖. So L grows without bound in every direction and attains its minimum; strict convexity gives uniqueness.
(c) Set ∇L = 0. With a constant column, Σp_i = Σy_i: the mean predicted probability equals the training frequency. With a group indicator column, the same holds inside that group.

**Credit and cases.** [Albert and Anderson 1984](https://doi.org/10.1093/biomet/71.1.1) (Biometrika 71:1-10; **not opened**) classify data as *completely separated* (some b has all ỹ_i b^T x_i > 0), *quasi-completely separated* (all ≥ 0, some equal to 0, no complete separator), or *overlapped*; the maximum likelihood estimate (MLE) exists iff they overlap. Read this statement in [Candès and Sur](https://arxiv.org/pdf/1804.09753), section 1.1, PDF p. 1-2, which also credits earlier conditions by Silvapulle 1981 and later work by Santner and Duffy. In the separated cases there is no finite maximiser. [Bishop](https://www.microsoft.com/en-us/research/uploads/prod/2006/01/Bishop-Pattern-Recognition-and-Machine-Learning-2006.pdf) p. 206: on separable data the sigmoid becomes a step, every training point gets probability 1, many separators tie, and this happens even when n far exceeds d; a penalty (MAP) removes it. Separability can be tested by linear programming (Candès-Sur section 1.1). With a penalty λ‖w‖²/2, λ>0, a unique minimiser always exists (λ‖w‖²/2 grows; ours). The score equation then reads X^T(y−p) = λw, so calibration-in-total survives only if the intercept is not penalised.

Full rank matters: with duplicated columns the probabilities are unique but the weights are not.

### 3.3 Second view: maximum entropy (ours proof; the duality is classical, Jaynes; Berger, Della Pietra and Della Pietra 1996, **neither opened**)
Among all q ∈ [0,1]^n with X^T q = X^T y, the fitted p̂ uniquely maximises Σ H(q_i), H(q) = −q log q − (1−q) log(1−q). Proof: −q_i log p̂_i − (1−q_i) log(1−p̂_i) = log(1+e^{ŝ_i}) − q_i ŝ_i. Summed, the right side depends on q only through (X^T q)^T ŵ, the same for q and p̂. Hence Σ KL(q_i‖p̂_i) = Σ H(p̂_i) − Σ H(q_i) ≥ 0. ∎ Meaning: the fit matches the chosen label statistics and assumes nothing else. It also says the features chosen *are* the model.

### 3.4 Computing it
**Gradient descent.** ∇²L ⪯ X^T X/4, so for the summed loss any step below 2/λ_max(X^TX/4) decreases L. Ferry: λ_max = 23.98, step below 0.083 for the sum, below 0.50 for the mean loss (ours). With mean-loss step 0.1 from zero: (−1.02, 0.40) after 100 steps, (−3.65, 1.06) after 1,000, (−4.249, 1.214) by 10,000.

**Newton = iteratively reweighted least squares (IRLS).** Bishop eqs. 4.92-4.100, p. 207-208: with R = diag(p_i(1−p_i)),
w_new = w − (X^T R X)^{-1} X^T (p−y) = (X^T R X)^{-1} X^T R z, z = Xw − R^{-1}(p−y).
Each step is weighted least squares on the "working response" z with weights equal to the Bernoulli variance p(1−p) (eqs. 4.101-4.102). Weights depend on w, hence the iteration. Name IRLS: Bishop cites Rubin 1983. The weights go to 0 on confidently classified points, so R can become ill-conditioned near separation.
**Ferry, Newton from zero (ours):** (0,0) L=4.159; (−2.8, 0.8) 2.606; (−3.884, 1.110) 2.485; (−4.221, 1.206) 2.4780; (−4.249, 1.214) 2.47799. Gradient norm 3.5, 0.69, 0.14, 0.0095, 6e-5: the error roughly squares once close. Five steps against thousands. At w = 0 the first Newton step is 4(X^TX)^{-1}X^T(y−1/2), a scaled least-squares line: 4·(−0.7, 0.2) = (−2.8, 0.8).
**At scale.** A Newton step costs O(nd² + d³) and d² memory. [Minka 2003](https://tminka.github.io/papers/logreg/minka-logreg.pdf) compares optimisers for penalised logistic regression and reports that conjugate gradient and quasi-Newton methods are fastest on large data, far ahead of iterative scaling (abstract). Pure Newton has no global convergence guarantee; libraries damp it (**not sourced**).

## 4. What the fit estimates

### 4.1 Population minimiser
Fix x, η = P(y=1|x). Expected loss at prediction q: −η log q − (1−η) log(1−q) = H(η) + KL(η‖q), where H(η) is the loss of the truth. Minimiser q = η, i.e. s* = logit η; best value H(η); excess = KL. Over all functions, the best score is the true log odds. For η = 0 or 1 it is approached, not attained.
**Linear class (ours; standard M-estimation).** w* minimises E[KL(η(x)‖σ(w^T x))] and satisfies E[x(σ(w*^T x) − η(x))] = 0, the population form of (c). If logit η is linear, σ(w*^T x) = η. If not, the fit is the KL projection; which η values it gets right depends on where x has mass, so moving the input distribution moves w* even though η is unchanged.
**Worked counterexample (ours).** x uniform on {−1,0,1} with η = 0.9, 0.1, 0.9. By symmetry the slope is 0, and the intercept is logit(19/30): every input gets 0.633. The score equations hold, and the model is *calibrated* (among inputs given 0.633, 63.3% are positive) and useless. Adding x² as a feature makes the model exact: logit η = −2.197 + 4.394 x². Calibration does not imply that p is the conditional probability given x.

### 4.2 Proper scoring rules
A loss on a predicted probability q is **proper** if E_{y~η} loss(y,q) is minimised at q = η, **strictly** proper if only there. [Gneiting and Raftery 2007](https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf) (JASA 102:359-378; written as scores to maximise): the logarithmic score (Example 3) and quadratic/Brier score (Example 1, Brier 1950) are strictly proper; every regular proper binary rule is S(p,1) = G(p) + (1−p)G'(p), S(p,0) = G(p) − pG'(p) for convex G (eq. 12, around p. 363-364; G(p)=p log p+(1−p)log(1−p) gives the log score). The log score has been criticised for being unbounded (Selten 1998, noted there). [Buja, Stuetzle and Shen 2005](https://sites.stat.washington.edu/wxs/Learning-papers/paper-proper-scoring.pdf) (unpublished draft, 3 Nov 2005): every proper rule is a mixture of cost-weighted misclassification losses (Theorem 1, after Shuford et al. 1966, Savage 1971, Schervish 1989); **absolute error |y−q| is not proper** because its expected value η(1−q)+(1−η)q is minimised at q = 0 or 1 (section 5); log loss has a *canonical link* (the logit) that makes the fitting problem convex (section 16); hinge loss is not proper and estimates no probabilities.

**Squared error after a sigmoid (ours).** (y − σ(s))² has the same population minimiser σ(s) = η. But its slope in s is 2(p−y)p(1−p), which vanishes when confidently wrong, and it is not convex in s: for y=1 the second derivative is negative when p < 1/3 (−0.119 at s=−2, +0.125 at s=0). So the case for log loss over Brier is optimisation and likelihood, not honesty. The log loss penalises a confident miss without bound, Brier by at most 1: that is the price, and one mislabelled point far on the wrong side pulls the fit (its push on w is (p−y)x, proportional to x).

| Loss on score s, label y | Population best score | Gives probability? | Convex in s |
| --- | --- | --- | --- |
| log loss | logit η | yes, σ(s) | yes |
| squared error on σ(s) | logit η | yes | no |
| squared error on s itself (LDA/linear regression on 0/1) | s = η | only if η is linear; leaves [0,1]; punishes "too correct" | yes |
| hinge | sign(2η−1) | no (see `svm`) | yes |

**Probit.** p = Φ(s) with Φ the normal CDF, motivated by a latent normal tolerance. [Cramer](https://papers.tinbergen.nl/02119.pdf) p. 3-4: after rescaling the two curves nearly coincide over the central range. The logit's gains are analytic: closed form, odds reading, gradient (p−y)x. (Tail behaviour differs: logistic tails are exponential, normal tails Gaussian; standard fact, **not sourced**.)

## 5. Why the log odds: the generative derivation

Bayes: p(1|x) = σ(a), a = log[p(x|1)/p(x|0)] + log[π_1/π_0]. For p(x|k) = N(μ_k, Σ) with **shared** Σ the quadratic terms cancel ([Bishop](https://www.microsoft.com/en-us/research/uploads/prod/2006/01/Bishop-Pattern-Recognition-and-Machine-Learning-2006.pdf) eqs. 4.64-4.67, p. 198): w = Σ^{-1}(μ_1−μ_0), w_0 = −½μ_1^TΣ^{-1}μ_1 + ½μ_0^TΣ^{-1}μ_0 + log(π_1/π_0). Prior enters only w_0 (p. 199): priors shift the boundary in parallel. Separate covariances give a quadratic score (p. 199-200).
More generally, if both class densities lie in one exponential family sharing the nuisance parameter, f(x|k) = g_k h(x,ψ) exp(θ_k^T x), the log odds are linear in x ([Efron 1975](https://www.uio.no/studier/emner/matnat/math/STK9200/h21/efron_jasa1975.pdf), eq. 1.13, p. 893). Independent binary features also give linear log odds (`naive-bayes`). **The converse fails:** linear log odds say nothing about p(x), and many non-Gaussian pairs have them. That is why logistic regression, which models only p(y|x), is the more robust estimator.
Count of parameters (Bishop p. 205): logistic regression M weights; shared-covariance Gaussian model M(M+5)/2 + 1.

## 6. History and credit

Main source: [J. S. Cramer, "The origins of logistic regression", Tinbergen Institute discussion paper TI 2002-119/4](https://papers.tinbergen.nl/02119.pdf) (PDF text is font-encoded; page numbers below are printed pages). All of this section is from it unless marked.
- **Growth curve.** Exponential growth Ẇ = βW leads to impossible values. Alphonse Quetelet asked his pupil Pierre-François Verhulst (1804-1849) to study it; Verhulst added a resistance term, Ẇ = βW(Ω−W), Ω the saturation level, whose solution is W(t) = Ω e^{α+βt}/(1+e^{α+βt}). Three papers, 1838-1847; the 1845 one names the curve **logistique**, without saying why (p. 3-5). Verhulst fitted by passing the curve through three observed points; limiting populations were badly estimated (p. 5).
- **Rediscovery.** Pearl and Reed (1920) derived it again for the US population, unaware of Verhulst; Yule (1925) credits Verhulst and revives the name "logistic" (p. 5-7).
- **A second root** is autocatalytic chemical reactions (Ostwald 1883, as quoted by Reed and Berkson 1929) (p. 7).
- **Bio-assay and probit.** The problem: fraction of animals killed against dose. Transforming frequencies to normal deviates goes back to Fechner; Gaddum (1933) and Bliss (1934) made it standard and Bliss named the **probit**, "probability unit" (p. 7-8). Maximum-likelihood fitting of the probit curve followed (Bliss, one paper with help from R. A. Fisher).
- **Logit.** Wilson and Worcester (1943) were probably first to use the logistic in bio-assay. **Joseph Berkson** (1899-1982), chief statistician at the Mayo Clinic and Reed's co-author on the autocatalytic paper, proposed it in [Berkson 1944](https://doi.org/10.1080/01621459.1944.10500699) (JASA 39:357-365, **not opened**) and coined **logit** by analogy with probit, "for which he was initially much derided" (p. 9). The establishment objected that the logit, unlike the probit, was not tied to a distribution of tolerances; Berkson's simultaneous attacks on maximum likelihood (he preferred minimum chi-squared) did not help. It was much easier to compute by hand (p. 9-10). Do **not** say Berkson invented the logistic function or was first to apply it.
- **Regression.** Parity with probit came slowly, about 1960-1970, as its analytic properties were seen: links to discriminant analysis, log-linear models, retrospective (case-control) sampling. Cox was among the first to exploit these, in articles in the 1960s and the book *Analysis of Binary Data* (1969) (p. 11). [D. R. Cox, "The regression analysis of binary sequences", JRSS B 20:215-242, 1958](https://doi.org/10.1111/j.2517-6161.1958.tb00292.x) is often cited as the origin of logistic regression; **not opened**, and Cramer does not discuss it. Say only that Cox 1958 is a standard early reference for modelling binary outcomes with a logistic law and covariates.
- **Multinomial** form: Cox (1966), independently Theil (1969). **McFadden** (1973) linked it to discrete choice theory; Nobel prize 2000 (p. 12-13).
- Software: the BMDP package (1977) was probably first to offer maximum-likelihood logit fitting from individual data (p. 12).
- Articles in statistics journals mentioning probit / logit (Table 1, p. 12): 1935: 6 / none; 1955: 53 / 23; 1970: 48 / 61; 1980: 93 / 147; 1990: 127 / 311.

## 7. Calibration

A predictor f is **calibrated** if P(y=1 | f(x)=q) = q for all q. Reliability diagram: bin predictions, plot positive fraction against mean prediction. Expected calibration error ECE = Σ_m (|B_m|/n)|acc(B_m) − conf(B_m)| ([Guo et al.](https://arxiv.org/pdf/1706.04599) eqs. 1-3, PDF p. 2-3); in multiclass work "confidence" is the top probability.

**Recalibration is logistic regression again.** Platt (1999) passed SVM scores f through 1/(1+exp(Af+B)), fitting A,B by maximum likelihood on held-out data, with softened targets y_+ = (N_++1)/(N_++2), y_− = 1/(N_−+2) ([Niculescu-Mizil and Caruana 2005](https://www.cs.cornell.edu/~alexn/papers/calibration.icml05.crc.rev3.pdf), eqs. 1-4, PDF p. 2; Platt's chapter **not opened**). It must be fitted on data not used to train the scorer: a model that separates its training set would turn into a 0/1 step (same page).

**Evidence, 2005** (same paper): eight binary problems, 4,000 training and 1,000 calibration cases, ten learners. SVMs and boosted trees push predictions away from 0 and 1 (sigmoid-shaped reliability curve); naive Bayes pushes toward 0 and 1; **logistic regression, neural nets and bagged trees are well calibrated as trained**, and recalibrating them does not help (PDF p. 3-4, 7). Isotonic regression (any monotone map) overfits small calibration sets: Platt wins below about 200-1,000 cases, isotonic is as good or better above 1,000 (p. 6-7). These nets and datasets were small.

**Evidence, 2017** ([Guo et al.](https://arxiv.org/pdf/1706.04599)): "modern neural networks are no longer well-calibrated". CIFAR-100: 5-layer LeNet has error 44.9% with confidence near accuracy; 110-layer ResNet error 30.6% but average confidence far above accuracy (fig. 1). ECE grows with depth, width and batch normalisation and falls with more weight decay (fig. 2; they say they cannot claim causality). Test error can improve (29% → 27%) while test log loss gets worse: overfitting the probabilities without overfitting the decisions (section 3, fig. 3). **Temperature scaling**, divide all logits by one T fitted by log loss on validation data, leaves accuracy unchanged and cuts ECE, e.g. CIFAR-100 ResNet-110 16.53% → 1.26%, CIFAR-10 ResNet-110 4.6% → 0.83% (Table 1, PDF p. 6; 15 bins). In the binary case it is Platt scaling with B = 0 and A = −1/T.

**Later test** ([Minderer et al. 2021](https://arxiv.org/pdf/2106.07998), "Revisiting the calibration of modern neural networks"): on ImageNet, MLP-Mixer, ViT and BiT are both more accurate and well calibrated compared with the models Guo studied; differences remain after temperature scaling; larger models tend to be worse calibrated *within* a family, but neither size nor pretraining data explains the gaps between families (e.g. BiT-R50x1 ECE after scaling 0.0185, 0.0182, 0.0185 for pretraining on 1.3M, 12.8M, 300M images); they speculate architecture matters (section 4, PDF p. 4-7; 100 equal-mass bins). So "newer and bigger means worse calibrated" did not hold as a general law.

**Logistic regression itself is over-confident when d/n is not small.** [Bai, Mei, Wang and Xiong 2021](https://arxiv.org/pdf/2102.07856), Theorem 1 (PDF p. 6): data from a true logistic model with standard Gaussian x, unpenalised fit, n,d → ∞ with d/n → κ small. For every predicted level q ∈ (0.5,1), q − P(y=1 | p̂(x)=q) → C_q κ + o(κ) > 0. Well-specified, underparameterised, and still over-confident, by order d/n; symmetric below 0.5. Not universal for other link functions (they construct an under-confident one). Penalisation reduces it (their discussion). This qualifies the 2005 finding, which used 4,000 examples and at most 200 attributes (ours reading: d/n ≤ 0.05).

## 8. High dimensions

Classical theory (d fixed, n → ∞): √n(ŵ − w) → N(0, I_w^{-1}); software p-values use this. [Sur and Candès](https://arxiv.org/pdf/1803.06964) (PNAS 2019; arXiv v4 read) study d/n → κ with Gaussian features and signal strength γ² = Var(x^T w) fixed. (Their p is our d, their β our w.)
- **Existence has a phase transition** ([Candès and Sur](https://arxiv.org/pdf/1804.09753), Theorem 1): there is a curve g(κ) with P(MLE exists) → 1 if γ < g(κ), → 0 if γ > g(κ). At γ=0 (labels independent of x) the threshold is κ = 1/2, which recovers Cover's separating-capacity result (1960s): 2 points per parameter. Stronger signal separates sooner.
- Within the existence region the MLE is **inflated**: ŵ_j behaves like α* w_j + σ* Z with α* > 1 (Theorem 2, PDF p. 10). n=4000, d=800, γ²=5: α* = 1.499 (figure 3 uses true coefficients drawn from N(3,16)). With κ = 0.1: α* = 1.1678.
- Variance is underestimated: in one setup the classical standard deviation is 2.66, the observed one about 4.75 (PDF p. 4).
- p-values are wrong: for a true null coefficient, P(p ≤ 5%) = 10.77%, P(p ≤ 0.1%) = 0.627% (Table 1, PDF p. 6).
- The rules of thumb "n ≥ 5d or 10d" do not protect (abstract). The likelihood-ratio statistic converges to a multiple of χ², not χ².
- Scope: Gaussian covariates with (in the main statements) independent features; unpenalised MLE.
Consequence: inflated weights mean probabilities pushed toward 0 and 1 (fig. 3b), the same direction as section 7.

## 9. Reading coefficients; intercept; imbalance

- One unit of x_j with the others fixed adds w_j to the log odds, multiplies the odds by e^{w_j}. ([ISLP](https://www.statlearning.com) section 4.3, p. 141-142: balance coefficient 0.0055 = change in log odds per dollar; p(default) = 0.0058 at $1,000 and 0.586 at $2,000.)
- **Odds ratio is not risk ratio** (ours): with ratio 3.37, p 0.5 → 0.771, p 0.01 → 0.033, p 0.99 → 0.997. Same weight, probability changes of 0.27, 0.023, 0.007.
- **Depends on the other columns.** ISLP Tables 4.2-4.3, fig. 4.3 (p. 142-144): student coefficient +0.4049 alone, −0.6468 once balance and income are included. Students carry higher balances: confounding.
- **Non-collapsibility (ours numbers; the phenomenon is classical, see Greenland, Robins and Pearl 1999, "Confounding and collapsibility in causal inference", Stat. Sci. 14:29-46, not opened).** Take logit p = −1 + 2x + z, x∈{0,1}, z = ±2 each with probability ½, **independent of x** (no confounding). Within each z group the odds ratio is e² = 7.39. Stratum risks: z=−2: 0.047 → 0.269; z=+2: 0.731 → 0.953. Averaged over z: 0.389 → 0.611, odds ratio 2.46. With z = ±4 it drops to 1.18. So omitting a feature that is unrelated to x still shrinks its coefficient. The risk difference averages properly (0.222 in each group and overall). Consequence: coefficients from models with different feature sets are not comparable.
- Units: rescaling x_j rescales w_j inversely; with a penalty, predictions change too. Correlated features give large standard errors. An odds ratio is associational, not causal, without further assumptions.
- **Sampling on the label (ours derivation; classical, Prentice and Pyke 1979).** Keep positives with probability r_1 and negatives r_0, independent of x. Then in the sample logit P_s(y=1|x) = logit P(y=1|x) + log(r_1/r_0). Only the intercept changes if the model is correct; subtract the log ratio. [King and Zeng 2001](https://gking.harvard.edu/files/0s.pdf) (Political Analysis 9:137-163), eq. 7, p. 144: with population fraction τ and sample fraction ȳ, corrected w_0 = ŵ_0 − log[((1−τ)/τ)(ȳ/(1−ȳ))]. Under misspecification this is less robust than weighting the likelihood (section 4.2 there). They also show that with rare events the finite-sample MLE **underestimates** the event probability and give a bias correction, and note [Firth 1993]'s penalty, which also works when data separate (their footnote 8; Firth **not opened**). Here "bias" for rare events is a different regime from section 8.
- **Infinite imbalance.** [Owen 2007](https://jmlr.org/papers/volume8/owen07a/owen07a.pdf), JMLR 8:761-773: n_1 positives fixed, negatives N → ∞. Intercept → −∞ like −log N; slopes converge to the β with x̄ = ∫x e^{x^Tβ}dF_0 / ∫e^{x^Tβ}dF_0, x̄ the mean of the positives (exponential tilt), under overlap and tail conditions (Theorem 8). With F_0 = N(μ_0,Σ_0): β → Σ_0^{-1}(x̄−μ_0). The rare class matters only through its mean.
- **Initial bias.** With zero weights the best constant score is log(π/(1−π)). Start there. `siglip` meets this as one positive per B−1 negatives.

## 10. Rival estimator: fit the Gaussians instead

- [Efron 1975](https://www.uio.no/studier/emner/matnat/math/STK9200/h21/efron_jasa1975.pdf), JASA 70:892-898. **If** classes are Gaussian with shared full covariance, logistic regression is less efficient than plug-in discriminant analysis. Asymptotic relative efficiency of error rate at equal priors, against Mahalanobis distance Δ: Δ = 0, .5, 1, 1.5, 2, 2.5, 3, 3.5, 4 → ARE 1.000, 1.000, .995, .968, .899, .786, .641, .486, .343 (table 1.12, p. 893). Abstract: "between one half and two thirds as effective" for statistically interesting parameters. Efron's own reason to use it anyway: it is valid under much weaker assumptions (p. 893).
- [Ng and Jordan 2001](https://proceedings.neurips.cc/paper_files/paper/2001/file/7b7a53e239400a13bd6be6c91c4f6c4e-Paper.pdf) (NIPS 14), pair naive Bayes (diagonal covariance for continuous inputs) with logistic regression; here n = number of features, m = examples. Proposition 1: the discriminative limit error is no larger. Proposition 2: it needs m = O(n). Lemma 3 and Theorem 4: naive Bayes parameters converge with m = O(log n), and its error approaches its limit that fast under conditions (Corollary 6). Fifteen UCI datasets, 1,000 splits: two regimes mostly appear; exceptions where data ran out. Their discussion: Efron's slower gain needs a full covariance (needs m linear in n) and a true Gaussian model. Caveats they state: no regularisation; on separable samples they picked a random separating hyperplane. A 2008 comment by Xue and Titterington disputes the generality of the two regimes (**not opened**; say "has been disputed" only if needed).
- Outliers: a point far on the correct side has p−y ≈ 0 and barely moves the logistic fit, but it moves class means and covariance.

## 11. Limits, open questions, reuse

- Linear boundary: one threshold in one feature cannot express "cancelled in calm and in storm"; add features (x², crosses, kernels, `mlp`).
- A network with a sigmoid output is logistic regression on learned features (Niculescu-Mizil section 4 makes this remark). Then L is no longer convex in all weights, and the theorem applies only to the last layer with features frozen (ours): that is exactly a *linear probe*.
- Softmax generalises it (`softmax`). Pairs: `siglip`; preference differences: `reward-models`, `dpo`.
- Open: a finite-sample, non-Gaussian account of calibration; why some architectures calibrate better (Minderer's speculation); calibration under distribution shift (they find decay under shift, slower for Mixer and ViT); calibration among subgroups not named by a feature.
- Check-yourself ideas: (1) data with 1% positives trained on a 50/50 sample: which number do you add to the score? (−log 99 = −4.60.) (2) Without an intercept, does mean prediction still equal the base rate? (No.) (3) Duplicate a column: what is unique? (4) Add a feature that separates one positive only, value 0 elsewhere (quasi-separation: its weight → ∞, others stay finite). (5) Double all data points: does ŵ change? standard errors? (No; divided by √2.) (6) Use loss |y − σ(s)|: what does the fit report? (0 or 1.)

## 12. Figures

In `public/figures/logistic/`. Licences not checked; record URL and "licence unchecked" in `book/reviews/logistic.md`. Embed as `<figure><img src="figures/logistic/NAME.webp" alt="..." /><figcaption>...</figcaption></figure>`. Priority: 1, 2, 3, 4, 5; 6 optional. Keep the old ferry SVG too if the writer can copy it (see section 2).

1. `bishop-gaussians.webp`: two Gaussian class densities (red, blue) and the posterior surface, a sigmoid across a straight boundary. Caption: "Two Gaussian classes with the same covariance (left) give a posterior that is a sigmoid of a linear function (right). Bishop, [Pattern Recognition and Machine Learning](https://www.microsoft.com/en-us/research/uploads/prod/2006/01/Bishop-Pattern-Recognition-and-Machine-Learning-2006.pdf), fig. 4.10, p. 199."
2. `mle-phase.webp`: region in (κ = d/n, γ = signal strength) where the MLE exists. Caption: "Below the curve a finite maximum likelihood estimate exists with probability tending to one; above it the data are separable. With no signal the threshold is d/n = 1/2. Sur and Candès, [A modern maximum-likelihood theory for high-dimensional logistic regression](https://arxiv.org/pdf/1803.06964), fig. 6(a), PDF p. 9."
3. `sur-candes-bias.webp`: two panels stacked. Top: fitted against true coefficients; black line slope 1, red slope 1.499. Bottom: true probability (black curve) against fitted ones (dots). Caption: "n = 4,000 and d = 800. Above, the fitted weights scatter around a line steeper than the diagonal. Below, the fitted probabilities pile up near 0 and 1 compared with the true ones (black). Sur and Candès, same paper, fig. 3, PDF p. 4, panels stacked."
4. `guo-reliability.webp`: LeNet against ResNet, confidence histograms and reliability diagrams. Caption: "The deeper network is more accurate and much more over-confident. Red bars are the gap to calibration. Guo, Pleiss, Sun and Weinberger, [On calibration of modern neural networks](https://arxiv.org/pdf/1706.04599), fig. 1, PDF p. 1."
5. `calibration-shapes.webp`: rows SVM, logistic regression, naive Bayes on one physics dataset (SLAC); columns: histogram of predictions before calibration, reliability points with fitted Platt sigmoid, points with isotonic fit. Both axes of the last two columns run 0 to 1 (predicted on x, fraction positive on y); the printed tick labels belong to the histograms. Caption: "SVM scores rescaled to [0,1] (top) bend as an S, logistic regression (middle) lies near the diagonal, naive Bayes (bottom) bends the other way. Niculescu-Mizil and Caruana, [Predicting good probabilities with supervised learning](https://www.cs.cornell.edu/~alexn/papers/calibration.icml05.crc.rev3.pdf), fig. 6, PDF p. 6, three rows and three columns of the original."
6. `ng-jordan.webp`: four of the fifteen learning curves; dashed = logistic regression, solid = naive Bayes (faint lines; the original is a low-contrast scan). Caption: "Test error against training set size: naive Bayes (solid) often leads with few examples and logistic regression (dashed) overtakes it, though not on every dataset. Ng and Jordan, [On discriminative vs. generative classifiers](https://proceedings.neurips.cc/paper_files/paper/2001/file/7b7a53e239400a13bd6be6c91c4f6c4e-Paper.pdf), fig. 1, four panels of fifteen." (Promoters shows no crossover within the data.)

## 13. Source ids for `book/sources.json`

Existing: `bishop`, `cs229`, `ngjordan`. New ids needed for: Cramer 2002, Candès-Sur 2018, Sur-Candès 2019, Guo 2017, Niculescu-Mizil-Caruana 2005, Minderer 2021, Bai et al. 2021, Gneiting-Raftery 2007, Buja et al. 2005, Efron 1975, King-Zeng 2001, Owen 2007, Minka 2003, ISLP (check whether present). PDFs are in `library/papers/<folder>/`: cramer02, candes-sur-phase, sur-candes, guo17, niculescu05, minderer-cal, bai21, gneiting07, buja05 (`buja05-uw.pdf`), efron75, kingzeng01, owen07, minka03, ngjordan.

## 14. Not opened or not verified

- Not opened: Cox 1958; Berkson 1944; Verhulst, Pearl-Reed, Yule, Gaddum, Bliss, Wilson-Worcester (all via Cramer); Albert-Anderson 1984 (statement via Candès-Sur); Platt 1999 (method via Niculescu-Mizil); Greenland-Robins-Pearl 1999; Firth 1993; Prentice-Pyke 1979; Xue-Titterington 2008; Jaynes and Berger et al. on maximum entropy.
- Proofs of Sur-Candès, Bai, Owen and Ng-Jordan were not checked; theorem statements and summaries were read.
- Efron's scan is a university course copy of the JSTOR article.
- Berkson's dates (1899-1982) and role are from Cramer.

## 15. Kept from the old plan

**Reject option.** The owner's notes ask for it beside section 6. Let a wrong class cost c_e, abstaining cost c_r < c_e and a right answer cost 0. The expected loss of predicting the more probable class is (1 - p_max) c_e, so the Bayes rule predicts when p_max > 1 - c_r/c_e and abstains when p_max < 1 - c_r/c_e (ours; Bishop section 1.5.3 and exercise 1.24 pose it). With two classes and c_r >= c_e/2 it never abstains.
