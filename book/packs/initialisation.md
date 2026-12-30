# Source pack: `initialisation` (Initialisation and variance)

"Ours" marks a derivation, computation or measurement made for this pack. None is claimed as new mathematics. "p." is the PDF page of the linked file unless "printed" is written. Simulations are in [initialisation-check.py](/home/dietcoke/.t3/projects/ml2/book/packs/initialisation-check.py), parts a to h. Run `python initialisation-check.py a` with a Python that has torch, numpy and scipy.

## 0. Assignment

- `src/graph.ts` line 101: tier 2, **full**, after `activations`, needs `mlp`, `activations`, `variance`. Title "Initialisation and variance". Question "Why can a deep network fail before its first update?" `lottery` depends on it.
- Satellites covered: `activations` and `residual`. No chapter file exists for any of the three.
- **Framing verdict: keep the anchor, its ten sections and their order.** Variance propagation is the right centre. It is elementary, exact for ReLU at finite width, and gives the rule used in practice. Dynamical isometry is a stronger, later condition. It belongs in one short subsection of section 6 and in an appendix.

### The entry, corrected

**Essence.** Backpropagation through a random deep network multiplies the mean squared gradient by a factor chi at each layer, so any factor other than one compounds exponentially with depth. Initialisation chooses the weight variance that makes chi equal to one, which controls the average over random networks but not the spread around it.

Grounding: chi^L is the mean squared singular value of the Jacobian ([Pennington et al. 2017](https://arxiv.org/pdf/1711.04735), p. 3). The spread grows with depth over width ([Hanin and Nica 2018](https://arxiv.org/pdf/1812.05994), Theorem 1, p. 2).

**Question.** Unchanged: the student can compute every gradient, but cannot predict why a 30-layer network receives none of useful size before its first update.

Corrections, with the section that gives the detail:

1. **Signals and gradients do not always share a factor.** They do for linear and ReLU units without bias. For tanh the signal scale q^l settles at a fixed point while gradients still change as chi^L. "Compounds for signals and gradients" is therefore too broad (5).
2. **chi = 1 is necessary for a deep plain network, and not sufficient.** Replace "depth is harmless only near chi = 1" with "the mean squared gradient neither grows nor decays when chi = 1". Spread, correlation between inputs, and training remain (5, 6, 10).
3. **5L/n is published.** It is Hanin and Nica's beta with p = 1/2 and equal widths (6).
4. **The independence problem has a precise answer.** For ReLU it is a theorem at finite width. In general it needs a condition on the output layer (5).
5. **Normalisation does not simply "reduce the dependence".** Batch normalisation in a plain ReLU network makes squared gradients grow by pi/(pi-1) = 1.467 per layer, whatever the weight variance (8). It helps depth in combination with residual connections.
6. **The residual factor 1 + alpha^2 needs a branch with zero conditional mean and unit gain.** If the branch ends in ReLU, alpha must be of order 1/L, not 1/sqrt(L) (7).
7. **He et al.'s "Xavier" baseline is n Var[w] = 1**, the forward condition only, and not Glorot's average of fan-in and fan-out (He p. 5, footnote 3).
8. **Murphy's pages** in the spine are PDF pages. PDF 477-483 is printed 447-453, and PDF 506-507 is printed 476-477 (online version of 18 April 2025).

### Boundaries

| Topic | Here | Owner |
| --- | --- | --- |
| Activations | The two integrals E[phi^2] and E[phi'^2], saturation and dead units as causes of a small factor | `activations` satellite, covered here; `swiglu` owns gated units |
| Residual | The factor 1 + alpha^2, the scale of alpha, and the degradation evidence | `residual` satellite, covered here |
| Pre-norm and post-norm | One sentence and a link | `block` |
| Smoothness, covariate shift, batch dependence | One sentence and a link | `batchnorm` |
| Infinite-width kernel, lazy training | One sentence and a link | `ntk` |
| Norm bound on a product of Jacobians | Use it, do not prove it | `gradients` |

### Notation

Layers l = 1..L, width n (n_l when widths differ), W^l of shape n_l x n_{l-1}. Preactivation h^l = W^l x^{l-1} + b^l, activation x^l = phi(h^l), input x^0. Weights have variance sigma_w^2/n_{l-1}. z is a standard normal variable. `book/notation.md` reserves h for the number of attention heads, so the chapter must say once that h^l is a vector of preactivations here. Schoenholz et al. write z for our h, and Poole et al. write h as we do.

### Reading budget

Body about 6,000 words, 30 minutes.

| Section | Words |
| --- | --- |
| 1 Introduction and history | 600 |
| 2 Symmetry | 300 |
| 3 Linear layers | 800 |
| 4 Activation functions | 800 |
| 5 Mean-field recursion and criticality | 1,100 |
| 6 Finite width and the Jacobian spectrum | 700 |
| 7 Residual connections | 700 |
| 8 Normalisation | 300 |
| 9 Evidence | 500 |
| 10 Limits and check yourself | 300 |

Everything in sections A1 to A6 below goes in appendices.

**The argument in one paragraph.** Weights must be random to break symmetry (2). A random layer multiplies the mean squared signal by a computable factor, and a stack multiplies the factors (3). The activation changes the factor (4). For a general activation the signal scale and the gradient factor are two different quantities, and the second one decides trainable depth (5). The factor is an average, and individual networks scatter around it (6). Changing the architecture to add small increments keeps the product bounded (7). Normalisation controls the forward scale, but has its own backward factor (8). Experiments confirm the depth limits, and show that a good scale does not remove every difficulty (9, 10).

## 1. Introduction and history

- **1986.** Rumelhart, Hinton and Williams: "To break symmetry we start with small random weights" (`rhw86`, printed p. 535, read by OCR of the page image).
- **1991.** Hochreiter's diploma thesis, in German, is commonly credited with the first analysis of vanishing gradients. We opened only its title pages and searched its text, so credit it through a later source. [Pascanu, Mikolov and Bengio 2013](https://arxiv.org/pdf/1211.5063) (p. 1) cite Bengio et al. 1994 for the vanishing and exploding problems in recurrent networks.
- **1998.** LeCun, Bottou, Orr and Muller, ["Efficient BackProp"](http://yann.lecun.com/exdb/publis/pdf/lecun-98b.pdf), section 4.6 (p. 13): for uncorrelated inputs of variance 1, draw weights with mean zero and standard deviation m^{-1/2}, where m is the fan-in. The purpose is to keep a scaled tanh in its linear region.
- **2006 to 2010.** Deep networks were trained after unsupervised pretraining (Hinton et al. 2006, cited in Glorot and Bengio p. 1).
- **2010.** [Glorot and Bengio](https://proceedings.mlr.press/v9/glorot10a/glorot10a.pdf) asked why training from random weights did so poorly, and derived a condition for the backward pass as well. They credit Bradley 2009 for observing that back-propagated gradients shrink going down (p. 6).
- **2013.** [Saxe, McClelland and Ganguli](https://arxiv.org/pdf/1312.6120) solved learning in deep linear networks and named dynamical isometry (p. 11).
- **2014.** [Sussillo and Abbott](https://arxiv.org/pdf/1412.6558) treated the log of the gradient norm as a random walk over layers (p. 3).
- **2015.** [He et al.](https://arxiv.org/pdf/1502.01852) derived the factor 1/2 for ReLU. In December, [ResNet](https://arxiv.org/pdf/1512.03385) reported degradation in networks that were already well scaled.
- **2016 to 2017.** [Poole et al.](https://arxiv.org/pdf/1606.05340) and [Schoenholz et al.](https://arxiv.org/pdf/1611.01232) gave the mean-field recursion, the order-to-chaos transition and a depth scale. Pennington et al. computed the whole singular value distribution.
- **2018.** [Hanin](https://arxiv.org/pdf/1801.03744), [Hanin and Rolnick](https://arxiv.org/pdf/1803.01719), and Hanin and Nica treated finite width.

Opening computation (ours, part d). Take 30 ReLU layers with n Var[w] = 1. The mean squared signal is multiplied by 1/2 per layer, so 2^{-30} = 9.3e-10 remains. A simulation at width 512 gave 1.0e-9. With n Var[w] = 2 it gave 0.91, where theory says 1.

## 2. Symmetry and random weights

**Proposition.** Suppose two hidden units of one layer have equal incoming weights, equal biases and equal outgoing weights. Then they receive equal gradients, and gradient descent keeps them equal.

*Proof.* Equal incoming weights give equal h, hence equal phi(h). Equal outgoing weights give equal delta = phi'(h) sum_k w_k delta_k. The gradients of the incoming weights are delta x^T, and those of the outgoing weights are delta_k phi(h). Both are equal for the two units. The update preserves equality, and induction over steps finishes the proof.

- With all weights zero and phi(0) = 0, every weight gradient in a network with a hidden layer is zero, since each contains a zero activation or a zero backward factor. Only the output bias learns.
- Random weights drawn from a continuous distribution differ with probability one. This fixes the need for randomness and says nothing about scale.
- Do not claim that every weight must be random. Fixup sets the last layer of each residual branch to zero (section 7), and biases are normally zero.
- Bishop 5.1.1 (`bishop`, printed p. 231) treats weight-space symmetries.

## 3. Variance propagation in linear layers

**Definition.** For W of shape n_out x n_in, the fan-in is n_in and the fan-out is n_out.

**Proposition 1 (one linear layer, exact).** Let the entries of W be uncorrelated, with mean zero and variance v, and independent of x. Then E[||Wx||^2 | x] = n_out v ||x||^2. If also delta is independent of W, then E[||W^T delta||^2 | delta] = n_in v ||delta||^2.

*Proof.* E[(sum_j W_ij x_j)^2 | x] = sum_{j,k} x_j x_k E[W_ij W_ik] = v ||x||^2, because the terms with j != k vanish. Sum over i. The second claim exchanges rows and columns.

**Which assumptions are needed.** He et al. assume that the elements of x_l are mutually independent and share a distribution (p. 3). Glorot and Bengio assume independent weights and equal input variances (p. 5). The proof above needs neither: x may be any fixed vector. It needs weights that are zero-mean, uncorrelated and independent of x. Independence from x holds at initialisation, because x^{l-1} depends only on earlier weights. It fails after the first update.

In terms of mean square per unit, ||x||^2/n, the forward factor is n_in v and the backward factor is n_out v. A stack multiplies them:

- forward: E||x^L||^2/n_L = (||x^0||^2/n_0) prod_l n_{l-1} v_l
- backward, for an independent output direction: the product of n_l v_l

**Glorot's compromise.** Forward preservation asks n_in v = 1 and backward preservation asks n_out v = 1. Glorot and Bengio (eqs. 10-12, p. 5) take the average

v = 2/(n_in + n_out), or the uniform law on [-a, a] with a = sqrt(6/(n_in + n_out)) (eq. 16).

The uniform bound follows from Var = a^2/3. It is exact in both directions only when the fans are equal.

**The conflict is bounded.** With fan-in scaling, the backward product is prod n_l/n_{l-1} = n_L/n_0. It telescopes and does not grow with depth. He et al. make this point (p. 4) and conclude that either condition alone suffices.

**Worked example (ours).** Layer 300 to 100. Fan-in scaling: v = 1/300, forward factor 1, backward 0.333. Fan-out: v = 1/100, forward 3, backward 1. Glorot: v = 0.005, forward 1.5, backward 0.5, a = 0.1225. Follow it with a layer 100 to 300 at fan-in scaling: v = 1/100, backward 3. The two backward factors multiply to 1.

**Older heuristic.** Glorot and Bengio call U[-1/sqrt(n), 1/sqrt(n)] the standard initialisation (eq. 1, p. 3). Its variance is 1/(3n), so the linear factor is 1/3. PyTorch's `nn.Linear` still uses this law by default, through `kaiming_uniform_(a=sqrt(5))` (read in the installed version 2.15). For ReLU the factor per layer is 1/6, ignoring the bias.

**Weight gradients hide the problem.** The gradient of W^l is delta^l (x^{l-1})^T, so its size is a product of a backward and a forward quantity. With equal widths and a common factor r, these scale as r^{L-l} and r^{l-1}. The product r^{L-1} is the same for every layer (Glorot and Bengio eq. 14, p. 5, and their Fig. 8). Similar weight-gradient norms across layers therefore do not show that chi is one.

**Figure:** `glorot-gradients.webp`.

## 4. Activation functions

An activation is needed because a composition of linear maps is linear. This section asks only how it changes the factor.

**Proposition 2 (ReLU, exact at finite width).** Let W have independent entries, symmetric about zero, without atoms, of variance sigma_w^2/n_in, with no bias. For fixed x != 0 let h = Wx and let u be any fixed vector. Write D = diag(1[h_i > 0]). Then

E||relu(Wx)||^2 = (sigma_w^2/2)(n_out/n_in)||x||^2 and E||D W u||^2 = (sigma_w^2/2)(n_out/n_in)||u||^2.

*Proof.* Let w be row i, with h = w.x and g = w.u. The laws of w and -w agree, so (h, g) and (-h, -g) have the same law. Hence E[1(h>0) g^2] = E[1(h<0) g^2]. Since h = 0 has probability zero, the two sum to E[g^2], and each is E[g^2]/2 = sigma_w^2 ||u||^2/(2 n_in). Sum over rows. The first claim is the case u = x.

**Corollary (He initialisation).** The factor is one for both passes when sigma_w^2 = 2, that is Var[w] = 2/n_in. For the leaky unit max(ah, h) the factor is sigma_w^2 (1 + a^2)/2, which He et al. give as eq. 15 (p. 5).

He et al. derive the forward case in eqs. 6-10 and the backward case in eqs. 11-14 (pp. 3-4), under their stronger independence assumptions. The sign-flip proof for the tangent vector is our short version of the idea in Hanin and Nica's Proposition 2 (pp. 6-8).

**The two integrals.** For Gaussian preactivations of variance q, an activation enters through

V(q) = E[phi(sqrt(q) z)^2] and G(q) = E[phi'(sqrt(q) z)^2].

Values at q = 1 (ours, part c):

| Activation | V(1) | G(1) | sigma_w^2 that gives chi = 1 at q = 1 | sigma_b^2 that holds q = 1 |
| --- | --- | --- | --- | --- |
| identity | 1 | 1 | 1 | 0 |
| ReLU | 0.5 | 0.5 | 2 | 0 |
| tanh | 0.3943 | 0.4644 | 2.153 | 0.151 |
| GELU | 0.4252 | 0.4559 | 2.194 | 0.067 |
| SiLU | 0.3558 | 0.3795 | 2.635 | 0.063 |
| sigmoid | 0.2934 | 0.0448 | 22.30 | -5.54, impossible |

**Saturation.** The sigmoid derivative is s(1-s) <= 1/4, so G <= 1/16 and chi <= sigma_w^2/16. With sigma_w^2 = 1 and no bias, q settles at 0.265 and chi = 0.0557. Ten layers multiply the mean squared gradient by 2.9e-13. A critical point with sigma_b^2 >= 0 exists only at large q, from about q = 45.6 with sigma_w^2 = 103 (ours, numerical). There most units are saturated and a few carry large gradients, so it is not a useful remedy.

Murphy gives the Jacobian diag(z(1-z))W for the sigmoid (eq. 13.73, PDF p. 479). Tanh has derivative 1 at zero, so it behaves as a linear unit at small q and saturates at large q.

**Glorot and Bengio's sigmoid result.** In networks with four hidden layers, the top hidden layer quickly saturated at zero and escaped only late. With five hidden layers it never escaped (p. 3). This is a training effect, so the chi calculation alone does not explain it.

**Dead units.** A ReLU unit that is inactive on every input receives no gradient (Murphy, PDF pp. 479-480). At initialisation without bias, each unit is inactive on one given input with probability 1/2. This is ordinary sparsity. A whole layer of width n is inactive on a given input with probability 2^{-n}, and the network then outputs a constant there. [Lu et al.](https://arxiv.org/pdf/1903.06733) (Theorem 3.2, p. 5) bound the probability that a network is born dead by 1 - prod(1 - 2^{-n_l}). For width 10 and 49 hidden layers this is 0.047 (ours). For width 100 it is negligible. Death during training comes from large updates and is a separate matter.

**Variants and when to use each.**

| Activation | Form | Suggested weight variance | Use and cost |
| --- | --- | --- | --- |
| tanh | tanh h | 1/n or Glorot; critical value depends on q | Bounded, zero-centred. Saturates. Can approach isometry |
| ReLU | max(0, h) | 2/n | Cheap, scale-free. Dead units, nonzero mean output |
| Leaky, PReLU | max(ah, h) | 2/((1+a^2)n) | Gradient on both sides, one more parameter |
| ELU | h, or a(e^h - 1) | by the integrals | Smoother mean, needs exp |
| SELU | scaled ELU | 1/n | Fixed point at mean 0, variance 1, for plain dense networks |
| GELU | h Phi(h) | about 2/n in practice; critical value depends on q | Smooth. Common in transformers |
| SiLU | h s(h) | as GELU | Smooth. Base of SwiGLU |

- Murphy recommends Glorot for linear, tanh, logistic and softmax, He for ReLU, and LeCun for SELU (PDF p. 483).
- ReLU's 1/2 is not a derivation for GELU. At q = 1 variance 2/n gives chi = 0.912 per layer for GELU (ours).
- [Glorot, Bordes and Bengio 2011](https://proceedings.mlr.press/v15/glorot11a/glorot11a.pdf), Table 1 (p. 6), CIFAR-10 error without pretraining: rectifier 50.86, tanh 52.62, softplus 53.20.
- [GELU](https://arxiv.org/pdf/1606.08415) (p. 5), CIFAR-10 median error of three runs: GELU 7.89, ReLU 8.16, ELU 8.41. CIFAR-100: 20.74, 21.77, 22.98. The authors' own test, and small margins.
- [SELU](https://arxiv.org/pdf/1706.02515): alpha = 1.6733, lambda = 1.0507 (pp. 4-5). The theorem assumes approximately normalised weights and independent activations.

## 5. The mean-field recursion and criticality

**Theorem 1 (forward scale).** Fix L. Let W^l have independent N(0, sigma_w^2/n) entries and b^l independent N(0, sigma_b^2) entries. Let phi be continuous with at most polynomial growth. As n grows, ||h^l||^2/n converges in probability to q^l, where

q^l = sigma_w^2 E[phi(sqrt(q^{l-1}) z)^2] + sigma_b^2,

and q^1 = sigma_w^2 ||x^0||^2/n_0 + sigma_b^2.

*Proof.* Condition on layer l-1. The entries of h^l are independent Gaussians with mean zero and common variance q_n^l = sigma_w^2 ||x^{l-1}||^2/n + sigma_b^2. This is exact. Suppose q_n^{l-1} converges to q^{l-1}. The entries of x^{l-1} are independent copies of phi(sqrt(q_n^{l-1}) z) given that number. Polynomial growth bounds their fourth moments, so by Chebyshev's inequality their mean square is within o(1) of V(q_n^{l-1}). V is continuous by dominated convergence. Thus q_n^l converges to q^l, and induction over the L layers finishes the proof.

Source: Poole et al. eqs. 2-3 (p. 2).

**The backward factor.** Define chi(q) = sigma_w^2 E[phi'(sqrt(q) z)^2]. For equal widths, the mean squared backward signal obeys m^{l} = chi(q^l) m^{l+1} (Schoenholz et al. eq. 15, p. 6, which has the extra factor n_{l+1}/n_l). At a fixed point q*, L layers give chi^L.

> **Main result.** In a wide random network the squared forward scale follows q^l = sigma_w^2 V(q^{l-1}) + sigma_b^2, while the mean squared gradient changes by chi = sigma_w^2 G(q) per layer. Its mean neither grows nor decays exponentially with depth only when chi = 1. For ReLU without bias both factors equal sigma_w^2/2, which gives Var[w] = 2/n.

**Why the backward step is legitimate.** The weights W^l appear in the forward pass, so delta^l and W^l are not independent in an obvious way. Three statements, in order of strength:

1. *Assumption.* Schoenholz et al. assume that backward weights are independent of forward weights (p. 6).
2. *Exact for ReLU.* Propagate a tangent vector forward: u^l = D^l W^l u^{l-1}. Given everything up to layer l-1, W^l is fresh, so Proposition 2 applies at each layer. Therefore, for every fixed unit u, E||Ju||^2 = (sigma_w^2/2)^L n_L/n_0, where J = dx^L/dx^0. A quadratic form that is constant on unit vectors is a multiple of the identity, so E[J^T J] is known. If v is independent of all weights with E[vv^T] = I, then E||J^T v||^2 = E tr(JJ^T) = n_L (sigma_w^2/2)^L. No independence between passes was assumed, and the width is arbitrary. (Ours, from the method in Hanin and Nica.)
3. *General phi, infinite width.* [Yang's Tensor Programs II](https://arxiv.org/pdf/2006.14548) proves that the independent calculation gives the right limit if the output layer is sampled independently, with zero mean, and is used nowhere else (Condition 1, "Simple GIA Check", p. 6).

**When it fails.** Yang (section 6.3, p. 9) uses the average of the last layer as output, and phi(z) = z^2. The independence rule predicts mean 0 and second moment 4 for the gradient at the first layer. Its true mean is 2. Our simulation at width 1000 gave mean 1.99 and second moment 7.93 with the average head, and 0.04 and 4.07 with a random head (part g). For 10 ReLU layers at chi = 1 the average head gave a gradient ratio of 6.9 where chi^L = 1, and the random head gave 1.05 +- 0.04.

**The same factor as sensitivity.** Poole et al. show that chi at q* is the slope at one of the map that sends the correlation of two inputs to its value one layer later (pp. 3-4). Derivation: for jointly normal u1, u2 of variance q and correlation c, d/dc E[phi(u1) phi(u2)] = q E[phi'(u1) phi'(u2)], by Gaussian integration by parts. Multiply by sigma_w^2/q* and set c = 1.

- chi < 1, the ordered phase: nearby inputs converge and gradients vanish.
- chi > 1, the chaotic phase: nearby inputs separate and gradients explode.
- chi = 1, the critical line: correlations approach their limit at a polynomial rate.

**Depth scale.** Schoenholz et al. write the mean squared gradient at layer l as proportional to exp(-(L-l)/xi) with xi = -1/log chi (eq. 16, p. 7). Their trained networks reached about six times the correlation depth scale xi_c (Fig. 5, p. 8). In the ordered phase the two scales agree. Treat "six" as a finding of those experiments.

**Worked example: tanh with sigma_b^2 = 0.05** (ours, part c).

| sigma_w^2 | q* | chi | -1/log chi | chi^30 |
| --- | --- | --- | --- | --- |
| 0.5 | 0.088 | 0.432 | 1.2 | 1.2e-11 |
| 1.0 | 0.194 | 0.759 | 3.6 | 2.6e-4 |
| 1.5 | 0.418 | 0.939 | 15.8 | 0.15 |
| 1.76 | 0.569 | 1.000 | very large | 0.99 |
| 2.0 | 0.722 | 1.048 | explodes | 4.0 |
| 3.0 | 1.428 | 1.209 | explodes | 296 |

Every row has a finite, stable q*. The forward scale looks healthy in all of them, yet the gradients differ by thirteen orders of magnitude. This is the reason to separate q from chi. Simulated gradient ratios at width 500, L = 30, were 3.0e-4, 0.89 and 351 for sigma_w^2 = 1, 1.76 and 3 (20 networks each).

**Correlation at criticality for ReLU.** With sigma_w^2 = 2 the map is f(c) = [sqrt(1-c^2) + c(pi - arccos c)]/pi. Start from orthogonal inputs, c = 0. After 1, 2, 5, 10, 20 and 50 layers c is 0.318, 0.494, 0.736, 0.872, 0.948 and 0.988 (part e). Distinct inputs become nearly parallel even though chi = 1. [Hayou et al.](https://arxiv.org/pdf/1902.06853) give 1 - c_l ~ 9 pi^2/(2 l^2) (Proposition 1, p. 5). For a class of smooth activations the rate is 1/l, which preserves differences longer (Proposition 3, p. 6).

**Figure:** `trainable-depth.webp`.

## 6. Finite width and the spectrum of the Jacobian

chi^L is an average in two senses: over random networks, and over directions of the input. Each hides a spread.

### Fluctuation between networks

**Theorem 2 (Hanin and Nica, Theorem 1, p. 2, with p = 1/2 and equal widths).** For ReLU networks with Var[w] = 2/n and Gaussian weights, log ||Ju||^2 is approximately normal with mean -beta/2 and variance beta = 5L/n. For unequal widths replace L/n by sum_l 1/n_l. Weights with fourth moment mu_4 (at unit variance) add a term 2(mu_4 - 3)||u||_4^4/n_1.

*Short proof for Gaussian weights (ours).* Given the past, the ratio of successive squared norms is R = (2/n) sum_i m_i g_i^2, with g_i standard normal and m_i independent fair bits. The sign-flip argument shows that m_i is independent of |g_i|. The law of R does not depend on the past, so the L ratios are independent and identically distributed. E[R] = 1 and Var[R] = (4/n)(3/2 - 1/4) = 5/n. For large n, log R has mean about -5/(2n) and variance about 5/n. Add L of them and apply the central limit theorem.

Three consequences:

- E||Ju||^4 = (1 + 5/n)^L exactly, which is 11.5 at n = 100, L = 50.
- The mean is 1, but the median is about e^{-beta/2}. Typical networks lose gradient, and rare ones carry the average.
- Width must grow in proportion to depth to keep the spread fixed.

| n, L | beta | Simulated variance of log ||Ju||^2 | Predicted median | Simulated median | Simulated mean |
| --- | --- | --- | --- | --- | --- |
| 100, 50 | 2.5 | 2.63 | 0.29 | 0.29 | 1.02 +- 0.09 |
| 400, 50 | 0.625 | 0.60 | 0.73 | 0.76 | 0.97 +- 0.04 |

(Part a, 1500 and 400 networks.) At n = 100, L = 50 the predicted 10th and 90th percentiles are 0.038 and 2.2, a factor of 58 between networks drawn from the same correct rule.

Linear Gaussian networks have beta = 2L/n. The simulation gave 1.03 against 1.0. Orthogonal weights with ReLU have about 3L/n (A2), and gave 1.60 against 1.47.

**Evidence.** Hanin and Rolnick trained narrow ReLU networks with the correct mean on MNIST. Epochs to 20% accuracy followed sum 1/n_l, whatever the order of the widths (Fig. 3, p. 6). Constant width 15 and alternating widths 30 and 10 share the same sum per pair, since 1/30 + 1/10 = 2/15.

**Figure:** `width-depth.webp`.

### Dynamical isometry

**Definition.** A network has dynamical isometry when all singular values of its input-output Jacobian J are close to one (Pennington et al., p. 1; Saxe et al., p. 11).

This is strictly stronger than chi = 1. The condition chi = 1 says that the mean of the squared singular values is one. Isometry says that each of them is.

**Example.** For a product of L square Gaussian matrices of variance 1/n, chi = 1. As n grows, the eigenvalues of JJ^T have mean 1 and variance L, and the largest singular value grows as sqrt(eL) (Pennington et al., pp. 4-5). At n = 400, L = 10 we measured mean 0.995, variance 9.98 and largest singular value 4.98. Half of the eigenvalues were below 0.001. A product of orthogonal matrices has every singular value equal to 1, at every depth.

| Critical network, L layers | Variance of eigenvalues of JJ^T | Isometry possible? |
| --- | --- | --- |
| Linear, Gaussian | L | no |
| Linear, orthogonal | 0 | yes, exactly |
| ReLU, Gaussian | 2L | no |
| ReLU, orthogonal | L | no |
| Hard tanh, orthogonal, fraction p linear | L(1-p)/p | yes, when p is about 1 - 1/L |

Source: Pennington et al., pp. 6-7. ReLU fails because about half of the units have derivative zero, so D removes half of the directions at each layer. Tanh can approach isometry by keeping q* small, where it is nearly linear.

**How the ideas relate.** The mean condition is what a scale rule can enforce. Isometry needs a choice of weight distribution (orthogonal), a choice of activation and a small q*. Hanin places his finite-width condition between the two (Hanin 2018, p. 4). Say in the chapter that chi = 1 is the first requirement and isometry an optional, stronger one.

**Figure:** `isometry-training.webp`.

## 7. Residual connections

A residual block computes x^l = x^{l-1} + alpha_l F_l(x^{l-1}). Its Jacobian is I + alpha_l F_l'. The identity term gives each layer a path that no weight matrix multiplies ([He et al. 2016](https://arxiv.org/pdf/1603.05027), eqs. 3-5, p. 3). `block` derives the unrolled sum.

**Proposition 3.** Suppose that, given its input, the branch satisfies E[F_l(x) | x] = 0 and E||F_l(x)||^2 = ||x||^2. Then E||x^L||^2 = ||x^0||^2 prod_l (1 + alpha_l^2).

*Proof.* Expand ||x + alpha F||^2 = ||x||^2 + 2 alpha x.F + alpha^2 ||F||^2 and take expectations given x. The cross term vanishes.

The conditions hold when the branch ends in a fresh zero-mean weight matrix, and earlier layers are He-scaled. The same argument applied to a tangent vector gives the same factor for gradients.

**Choice of alpha.** The product stays bounded if and only if sum alpha_l^2 is bounded. With equal alpha:

| alpha | Product | L = 100 | Simulated, n = 200 |
| --- | --- | --- | --- |
| 1 | 2^L | 1.27e30 | 1.27e30 |
| 1/sqrt(L) | tends to e | 2.70 | 2.68 |
| 1/L | tends to 1 | 1.01 | 1.01 |

(Part f, 300 networks.) So alpha^2 of order 1/L suffices, and at alpha = 1/sqrt(L) each branch keeps the largest order that is still safe.

**The condition matters.** If the branch ends in ReLU, its output is nonnegative and the cross term is positive. With alpha = 1/sqrt(L) and L = 100 the simulated mean square was 2.2e4, against 2.7 in the zero-mean case. With alpha = 1/L it was 1.36. For a signal close to a positive multiple of the all-ones vector, the factor is about 1 + 2 alpha/sqrt(pi) + alpha^2 (ours), so sum alpha_l must converge. This agrees with Hanin and Rolnick, whose Theorem 6 (p. 9) requires sum eta_l < infinity for modules with ReLU output. The rules sum alpha_l^2 < infinity and sum alpha_l < infinity differ because the branches differ.

**What the skip changes.** Without it, the factor per layer is the gain of the branch, and any constant error is exponential in L. With it, the branch gain enters multiplied by alpha^2. If the gain is c, the product is about exp(c) at alpha^2 = 1/L. An error in c changes a constant and not an exponent.

The skip alone is not enough: with alpha = 1 the mean square doubles per block. [De and Smith](https://arxiv.org/pdf/2002.10444) report that skips without normalisation or scaling raise trainable depth only about twofold (p. 2).

**Variants.**

| Method | Rule | Use and cost |
| --- | --- | --- |
| [GPT-2](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf), p. 4 | Scale residual weights by 1/sqrt(N) for N residual layers | Free. Combined with pre-norm |
| [Fixup](https://arxiv.org/pdf/1901.09321), p. 5 | Scale the other weights in an m-layer branch by L^{-1/(2m-2)}, last layer zero, add scalar biases and multipliers | No normalisation. Needs strong regularisation |
| [SkipInit](https://arxiv.org/pdf/2002.10444), p. 3 | Learnable scalar per branch, starting at 0 or 1/sqrt(L) | One scalar per branch |
| [ReZero](https://arxiv.org/pdf/2003.04887), p. 3 | alpha_l learnable, starting at 0 | The Jacobian starts as the identity. Branch weights get no gradient on step one |
| Batch norm on the branch | Input variance grows as l, branch stays at 1, so its share is 1/(l+1) | De and Smith's explanation, pp. 2-3 |

**Two exponentials that remain.** [Yang and Schoenholz](https://arxiv.org/pdf/1712.08969) show that skips make tanh networks subexponential, while unscaled ReLU residual networks still grow exponentially. The best initial variance depends on depth, so Xavier and He are not optimal there (p. 1).

## 8. Normalisation

- **What it does.** Batch and layer normalisation divide by a measured standard deviation, so the forward scale is reset at every layer and every step. Initialisation acts only at step zero.
- **Scale invariance.** BN((aW)u) = BN(Wu), the derivative with respect to u is unchanged, and the derivative with respect to aW is divided by a ([Ioffe and Szegedy](https://arxiv.org/pdf/1502.03167), section 3.3, p. 5). The forward scale of W then no longer matters, but the effective step size does.
- **What it does not do.** [Yang et al. 2019](https://arxiv.org/pdf/1902.08129) prove that gradients in plain fully connected networks with batch normalisation explode for every nonlinearity (Theorem 3.9, p. 9). For ReLU and large batches the rate is pi/(pi-1) = 1.467 per layer (Theorem 3.10). Changing the weight variance cannot remove it.

Our simulation at width 500, batch 128, 50 layers gave squared-gradient growth of 1.46 to 1.48 per layer with batch normalisation (three networks), 0.97 to 1.02 with layer normalisation, and 1.00 with He scaling and no normalisation (part h). Over 50 layers 1.467^50 = 2.1e8.

*Heuristic for the number (ours).* After normalisation and ReLU a unit has mean square 1/2 and variance 1/2 - 1/(2 pi). The backward pass multiplies by sigma_w^2/2. Batch normalisation removes the mean over examples, so it divides by the variance, sigma_w^2 (1/2 - 1/(2 pi)). The ratio is pi/(pi - 1), and sigma_w cancels. This presumes that examples have become uncorrelated. Layer normalisation divides by sigma_w^2/2, which gives 1.

- Hence normalisation and residual connections work together: the block feeds a normalised copy to the branch and leaves the sum alone. Link to `block`.
- [Santurkar et al.](https://arxiv.org/pdf/1805.11604) (pp. 1-3) dispute that batch normalisation works by reducing covariate shift. Leave this to `batchnorm`.

## 9. Evidence

**Depth and ReLU scaling** (He et al. 2015, pp. 5-6).

- 22 layers: both initialisations converge. Theirs reduces the error sooner (Fig. 2).
- 30 layers (27 convolutional, 3 dense): theirs converges, and n Var[w] = 1 stalls completely (Fig. 3).
- The predicted signal loss in standard deviation is 2^{-L/2}: 4.9e-4 at 22 and 3.1e-5 at 30. The theory gives the decay. It does not predict that the boundary lies between these depths.
- A 14-layer model: 33.90/13.44 top-1/top-5 error with the old rule, 33.82/13.34 with theirs. The authors see no clear superiority in accuracy.
- The 30-layer model reached only 38.56/16.59. Training it was possible, and it was worse than 14 layers.
- Fixed standard deviation 0.01 in a VGG model shrinks the gradient from conv10 to conv2 by 1/(5.9 x 4.2^2 x 2.9^2 x 2.1^4) = 1/(1.7e4) (p. 5; product checked).

**Figure:** `he-depth.webp`.

**Tanh scaling** (Glorot and Bengio, Table 1, p. 7, five hidden layers, test error %).

| Network | Shapeset | MNIST | CIFAR-10 | Small-ImageNet |
| --- | --- | --- | --- | --- |
| Tanh, standard | 27.15 | 1.76 | 55.9 | 70.58 |
| Tanh, normalised | 15.60 | 1.64 | 52.92 | 68.57 |
| Softsign, standard | 16.27 | 1.64 | 55.78 | 69.14 |
| Softsign, normalised | 16.06 | 1.72 | 53.8 | 68.13 |
| Sigmoid | 82.61 | 2.21 | 57.28 | 70.66 |

The gain is large for tanh and small or absent for softsign. On MNIST normalised softsign is worse.

**Mean-field depth.** Schoenholz et al. trained tanh networks of depth 10 to 300 on MNIST and CIFAR-10. Trainable depth peaks near the critical sigma_w^2 (Fig. 5, p. 8).

**Isometry.** Pennington et al. compared critical networks with L = 200, n = 400 on CIFAR-10. Orthogonal tanh with sigma_w^2 = 1.05 learned fastest, and orthogonal weights helped little for ReLU (Fig. 4, p. 7). All of them had chi = 1. [Xiao et al.](https://arxiv.org/pdf/1806.05393) trained 10,000-layer tanh convolutional networks without skips or normalisation, reaching 99% on MNIST and 82% on CIFAR-10 (p. 8). This proves trainability. The accuracy is well below that of contemporary residual networks.

**Degradation** (ResNet, Table 2 and p. 5). ImageNet top-1 error for 18 and 34 layers: plain 27.94 and 28.54, residual 27.88 and 25.03. The 34-layer plain network also has higher training error. The plain networks used batch normalisation, and the authors checked that gradients had healthy norms. They argue that vanishing gradients are unlikely to be the cause. **Do not present residual connections as a cure for vanishing gradients alone.**

**Figure:** `degradation.webp`.

**A direct counterexample to "stable variance is enough"** (De and Smith, Table 1, p. 4; CIFAR-10 test accuracy, Wide-ResNet without normalisation).

| Branch rule | Depth 16 | 100 | 1000 |
| --- | --- | --- | --- |
| Batch normalisation | 93.5 | 94.7 | 94.6 |
| alpha = 1/sqrt(blocks) | 93.0 | 94.2 | 94.2 |
| alpha = 0, learnable | 93.3 | 94.2 | 94.3 |
| alpha = 1 | 93.0 | fails | fails |
| Divide sum by sqrt(2) | 92.4 | 88.9 | fails |

The last row keeps the forward variance constant and still fails at depth. De and Smith conclude that stable forward propagation is not sufficient (p. 5). Our reading of the cause: dividing the sum shrinks the identity path by sqrt(2) per block.

**Competing explanations of skips.**

- [Balduzzi et al.](https://arxiv.org/pdf/1702.08591): with chi = 1, the correlation between gradients at two inputs still decays as 2^{-L} in plain ReLU networks (Theorem 1, p. 5; stated for typical inputs under their activation assumptions). Batch-normalised residual networks decay as 1/sqrt(L) (p. 6).
- [Veit et al.](https://arxiv.org/pdf/1605.06431): in a trained 54-block network most gradient comes from paths 5 to 17 blocks long (pp. 6-7).
- [Orhan and Pitkow](https://arxiv.org/pdf/1701.09175): skips remove singular regions of the loss (p. 1).

These are not exclusive, and none is settled as the single cause.

## 10. Limits

1. **Training leaves the random regime.** Proposition 1 needs weights independent of the activations. Glorot and Bengio say that simple variance calculations cannot be used during learning for this reason (p. 6). Pennington et al. find that the smallest q* is not the one that best keeps isometry later in training (Fig. 6, p. 9).
2. **Limits do not commute.** Theorem 1 fixes L and sends n to infinity. When L/n is fixed, section 6 applies.
3. **chi = 1 is not a guarantee of learning, and chi != 1 is not a proof of failure.** Adam rescales gradients per coordinate, so a uniform small factor matters less than lost information about the input. This sentence is our reading. Schoenholz et al. saw a similar depth limit with RMSProp on MNIST.
4. **Generalisation is a separate question.** He et al. found no accuracy gain at 14 layers.
5. **Width.** The rule fixes scales at step zero. How learning rates should change with width is a different problem (A5).
6. **Skips are not strictly necessary.** [Martens et al.](https://arxiv.org/pdf/2110.01765) trained skip-free networks as fast as a standard ResNet on ImageNet with K-FAC, but not with SGD (pp. 101-102).

**Practical rule.** Use 2/n_in for ReLU-like units, and Glorot or 1/n_in for tanh. In a residual stack, use pre-norm or scaled branches, with alpha about 1/sqrt(L) or zero. Check the library default. Measure the scale of h^l and of its gradient per layer on one batch before training.

**Common errors.** Using weight-gradient norms to diagnose decay (3). Using fan-out by accident for a transposed weight. Reading "unit variance" as centred variance: He's condition concerns E[x^2], and ReLU outputs have a nonzero mean.

### Check yourself

1. A plain network uses the activation phi(h) = |h|, with no bias. Which weight variance gives chi = 1? *Answer:* phi'^2 = 1 almost everywhere, so chi = sigma_w^2 and Var[w] = 1/n. V(q) = q gives the same forward factor. No unit is dead. With orthogonal weights every singular value of the Jacobian is 1, so isometry holds exactly, but inputs x and -x become identical.
2. Dropout keeps each unit with probability r and divides by r. What happens to the ReLU rule? *Answer:* the second moment gains a factor 1/r, so the factor is sigma_w^2/(2r) and Var[w] = 2r/n keeps the forward scale. Schoenholz et al. show that dropout removes the critical point for correlations (p. 5).
3. A 50-layer tanh network has healthy activations at every layer, and its first layer does not learn. Is this possible? *Answer:* yes. q* is stable while chi^L is tiny, as in the table of section 5.

## Appendix material

### A1. The correlation map

For two inputs with preactivation correlation c and common q*,

c' = [sigma_w^2 E[phi(u1) phi(u2)] + sigma_b^2]/q*,

with u1 = sqrt(q*) z1 and u2 = sqrt(q*)(c z1 + sqrt(1-c^2) z2) (Poole et al. eqs. 5-7, pp. 3-4). The point c = 1 is always fixed, with slope chi.

For ReLU at sigma_w^2 = 2, let c = 1 - e. Expansion gives f(1 - e) = 1 - e + (2 sqrt(2)/(3 pi)) e^{3/2} + O(e^{5/2}). So e decreases by k e^{3/2} per layer, with k = 2 sqrt(2)/(3 pi). Comparison with de/dl = -k e^{3/2} gives e ~ 4/(k^2 l^2) = 9 pi^2/(2 l^2). At l = 100 the iteration gives 0.00358 and the formula 0.00444. At l = 1000 they are 4.3e-5 and 4.4e-5. The formula is poor below about 100 layers.

### A2. Orthogonal weights and isometry

- **Construction.** Take a QR factorisation of a Gaussian matrix, with the signs of R's diagonal moved into Q. Multiply by the gain, sqrt(2) for ReLU.
- **Linear case.** J is a product of orthogonal matrices, so J^T J = I.
- **Fluctuation with ReLU (ours).** Qv is uniform on the sphere. The ratio R = 2 sum m_i s_i^2 has mean 1. With E[s^4] = 3/(n(n+2)) and E[s_i^2 s_j^2] = 1/(n(n+2)), Var[R] = 3/(n+2). So beta is about 3L/n, against 5L/n for Gaussian weights.
- **Largest squared singular value at criticality** (Pennington et al., pp. 6-7): about eL/p for Gaussian weights and eL(1-p)/p for orthogonal, where p is the fraction of linear units. We measured 7.18 and 4.88 for the singular values at L = 10, n = 400 with ReLU, against 7.37 and 5.21.
- **Learning.** Saxe et al. show depth-independent learning time in linear networks with orthogonal weights, and not with scaled Gaussian weights (Fig. 6, p. 10). [Hu, Xiao and Pennington](https://arxiv.org/pdf/2001.05992) prove for deep linear networks that the width needed for convergence is independent of depth with orthogonal weights (Theorem 4.1, p. 4), and needs nearly linear growth with Gaussian weights (section 5).
- **Cost.** A QR per matrix, cubic in n, once. [LSUV](https://arxiv.org/pdf/1511.06422) starts from orthonormal weights and divides each layer by its measured output deviation (Algorithm 1, p. 3).
- **CReLU, looks-linear.** Mirrored weights make W relu(x) - W relu(-x) = Wx, so the network starts linear and can be isometric (Balduzzi et al., p. 7).

### A3. Convolutional fan counts

For a k x k kernel with c input and d output channels, fan-in is k^2 c and fan-out is k^2 d (He et al., pp. 3-4). Example: 3 x 3, 64 to 128 channels. Fan-in 576, fan-out 1152, He standard deviations sqrt(2/576) = 0.0589 and sqrt(2/1152) = 0.0417. For g groups replace c by c/g. The fan-out count ignores stride and image borders. Xiao et al. give the mean-field theory and the delta-orthogonal kernel, which is zero except for an orthogonal matrix at the centre.

### A4. The general fluctuation theorem

State Hanin and Nica's Theorem 1 with beta = (3/p - 1) sum_l 1/n_l + (mu_4 - 3)||u||_4^4/(p n_1). Here p = 1 is linear and p = 1/2 is ReLU. The weights must be symmetric, without atoms, with all moments finite. The theorem bounds the distance to the log-normal law by a constant times (sum 1/n_l^2)^{1/5}. Hanin 2018 (Theorem 1, p. 8) proves the finite-width mean and fourth moments that grow exponentially in sum_l 1/n_l.

### A5. Width scaling of learning rates (muP)

[Yang et al. 2022](https://arxiv.org/pdf/2203.03466), Table 3 (p. 5): input and hidden weights have variance 1/fan_in, and output weights 1/fan_in^2, with matching changes to SGD and Adam learning rates. In the standard parameterisation, activations of unit scale at step zero blow up with width during training (p. 1). This is the exact sense in which initial variance is only half of a scaling rule. The paper finds transfer across depth fragile (p. 37). `ntk` owns the kernel and feature-learning limits.

### A6. Shaping instead of scaling

Deep Kernel Shaping modifies the activation so that the maps for q and c stay well behaved over the whole network (Martens et al.). SELU does this for mean and variance through its two constants. Include in one paragraph, or omit.

## What must survive

- Nothing to preserve in `initialisation`, `activations` or `residual`: no chapter file, interactive figure, check script or revision prompt was found for them.
- From `docs/CHAPTERS.md`: "Compare saturation and active regions. Initialisation controls starting input scales"; "Track signal variance with depth. Lottery tests specific starting values after pruning"; "Track identity and learned paths through addition. Block places normalisation around them".
- Graph links: `lasso` to `activations` (soft threshold as a pair of shifted ReLUs) and `boosting` to `residual` (corrections to a running sum).
- Do not contradict `block`: its rough model has variance 1 + L in pre-LN, for independent changes of unit variance. That is additive because normalisation fixes the branch input. Our 2^L is for a branch whose size follows its input. State the difference.
- `ntk` already explains the scale factor in a two-layer network and the infinite-width kernel. Link, do not repeat.

## Open points, resolved

| Point in the spine | Result |
| --- | --- |
| Justify the gradient independence assumption | Exact for ReLU by sign symmetry. For general phi, Tensor Programs II, Condition 1, in the infinite-width limit. Counterexample reproduced |
| Published form of 5L/n | Hanin and Nica 2018, Theorem 1. Rerun here: 2.63 and 0.60, against 2.5 and 0.625 |
| ResNet p. 5 on vanishing gradients | Confirmed. Reported in section 9 |
| 22 against 30 layers | Confirmed. The baseline is n Var[w] = 1 |
| eta against eta^2 in residual scaling | Both correct, for different branches (section 7) |

A caution: Hanin and Rolnick (p. 4) say that Keras and PyTorch truncate the He normal law. In PyTorch 2.15, `kaiming_normal_` calls `normal_` without truncation. We did not check the 2018 version or Keras. Omit the claim.

## Figures

All are in `public/figures/initialisation/`, under 75 KB. We viewed each at 390 px. Panels were restacked vertically, and nothing else was changed.

| File | Caption | Source |
| --- | --- | --- |
| `glorot-gradients.webp` | Back-propagated gradients in a five-layer tanh network at initialisation. With the standard rule (top) they narrow from layer 5 to layer 1. With the normalised rule (bottom) the layers agree. | Glorot and Bengio 2010, Fig. 7, printed p. 254 |
| `he-depth.webp` | Top-1 validation error for 22 layers (top) and 30 layers (bottom). Variance 2/n (red) trains both. Variance 1/n (blue) trains the first and stalls on the second. | He et al. 2015, Figs. 2 and 3, p. 5 |
| `trainable-depth.webp` | Training accuracy of tanh networks by depth L and weight variance, from low (black) to high (red). Dashed lines are multiples of the predicted depth scale. (a), (c), (d) MNIST and (b) CIFAR-10. | Schoenholz et al. 2017, Fig. 5, p. 8 |
| `width-depth.webp` | Epochs to 20% test accuracy on MNIST for narrow ReLU networks with He weights, against depth (a) and the sum of reciprocal widths (b). | Hanin and Rolnick 2018, Fig. 3, p. 6 |
| `isometry-training.webp` | Test accuracy by step for critical networks of 200 layers. Blue: tanh, variance 1.05. Red: tanh, variance 2. Black: ReLU, variance 2. Solid lines are orthogonal weights, dashed lines Gaussian. | Pennington et al. 2017, Fig. 4, p. 7 |
| `degradation.webp` | ImageNet error during training. Thin lines are training error, bold lines validation error. The plain 34-layer network (top) is worse than 18 layers in both. With residual connections (bottom) the order reverses. | He et al. 2015 (ResNet), Fig. 4, p. 5 |

**Licences.** The five arXiv papers carry the arXiv non-exclusive distribution licence, which grants readers no reuse right (checked on the abstract pages). We did not find a reuse licence for the Glorot and Bengio figure. Use all six as credited quotations, with permission unverified. Tick labels in `trainable-depth` are small at 390 px, so the caption should carry the ranges: L from 10 to 300, sigma_w^2 from 1 to 4.

If the chapter has room for one interactive figure, plot log mean square against layer for q and for the gradient, with sliders for sigma_w^2 and depth and a choice of ReLU or tanh. The recursion of section 5 is enough to compute it.

## Not opened or not verified

- Hochreiter 1991 (German) was not read. Bengio et al. 1994, Bradley 2009, Hinton et al. 2006 and Maas et al. 2013 were not opened. They are credited through the papers that cite them.
- Proofs in Tensor Programs II, Hanin and Nica, Yang et al. 2019 and Pennington et al. were not checked line by line. Our simulations agree with the formulas quoted.
- Theorem 3.10 of Yang et al. extracts poorly from the PDF. We read the large-batch limit as pi/(pi-1), which matches the printed 1.467 and our simulation.
- Balduzzi et al.'s Theorem 1 rests on assumptions about co-activation that we did not reproduce.
- The approximation 1 + 2 alpha/sqrt(pi) + alpha^2 in section 7 is a large-width heuristic.
- No network was trained for this pack. Every training result is quoted.

## Source folders

Under `/home/dietcoke/.t3/projects/ml2/library/papers/`: `glorot10`, `he15`, `poole16`, `schoenholz17`, `resnet`, `he16id`, `saxe13`, `pennington17`, `xiao18`, `hanin18`, `hanin-rolnick`, `hanin-nica`, `hayou19`, `yang-schoenholz17`, `bn-meanfield`, `tp2`, `mup`, `sussillo`, `lecun98b`, `fixup`, `skipinit`, `rezero`, `shattered`, `veit16`, `orhan`, `lsuv`, `hu-orth`, `dks`, `selu`, `gelu`, `glorot11`, `dying-relu`, `santurkar18`, `batchnorm`, `gpt2`, `rhw86`, `pascanu13`, `hochreiter91`, `pml-book`, `bishop`.
