# Source pack: `backprop` (Backprop and autodiff)

"Ours" marks a derivation, computation or measurement made for this pack. None is claimed as new mathematics; the finisher should check it. PDF pages are marked "PDF p."; other page numbers are printed. Local folders are in section 14.

## 0. Assignment

- `src/graph.ts`: tier 2, **full**, after `mlp`. Title "Backprop and autodiff". Question "How do we find every weight gradient without repeating the whole calculation?" Needs `gradients`, `chain`, `mlp`. `residual`, `batchnorm`, `layernorm`, `rnn`, `lstm`, `autoencoders`, `gan`, `diffusion`, `learned-masks`, `lora`, `checkpointing` build on it.
- There is no `book/chapters/backprop.mdx` yet.
- The old plan: `backprop` covers satellites `chain` and `checkpointing`.

### The entry, corrected

**Essence.** The derivative of a scalar output with respect to an intermediate value is the sum, over the operations that use it, of their own derivatives times a local slope. Visiting the graph once in reverse therefore yields every partial derivative. If each operation's backward rule costs at most a constant times the operation, all of them together cost a constant multiple of one evaluation. The price is memory: the forward values must be kept or recomputed.

**Question.** The student can apply the chain rule to a chain of layers, but not to shared values, and cannot bound the cost or say what must be stored.

Corrections to the entry (details in the sections named):

1. **The cost bound is per operation, not per edge.** "Visits each edge once" gives the bound only when each elementary operation has a backward rule costing at most (ω−1) times the operation. State that as the hypothesis (section 4).
2. **ω is settled.** For {+, −, ×, ÷, scalar operations}: ω = 3 counting multiplications and divisions, ω = 5 counting all arithmetic operations, counting the forward pass too (Morgenstern 1985; Baur and Strassen 1983). The "4" is a count of circuit nodes (Kaltofen 1993). Section 6.
3. **Werbos 1974 is not a trained neural network.** The thesis gives the general method ("dynamic feedback") for statistical models, with only brief remarks on networks. Schmidhuber dates the first network-specific application to Werbos 1981/1982. So "Werbos (its use in networks)" needs that date (section 1).
4. **Linnainmaa did not compute training gradients.** The 1976 paper propagates rounding errors; the coefficients it computes are the partial derivatives of the result with respect to every intermediate, by a reverse sweep over a stored table. That is reverse mode, under another purpose.
5. **"Original popular paper" (rhw86) is right; "origin" is not.** The 1986 letter itself credits Parker and Le Cun with independent variants (p. 535). Murphy (p. 438) credits Bryson and Ho 1969 and Werbos 1974.
6. **Memory sqrt(n)** is for n equal layers in a chain, and counts stored activations in units of one layer (section 7).
7. **Baydin's "c < 6, typically 2-3"** (p. 13) is a count of operations of value-and-Jacobian per output; its own timing table is wall-clock of one library.

## 1. History and credit

Order: control theory, then the general algorithm, then software, then neural networks. The threads were largely unaware of each other.

- **Control theory, 1960s.** Gradients through multi-stage systems, propagated backwards in time: Kelley 1960, Bryson 1961, Bryson and Ho 1969; Dreyfus 1962 gave a derivation by the chain rule alone ([Schmidhuber 2015](https://arxiv.org/pdf/1404.7828), PDF p. 11; originals not opened). Schmidhuber notes these propagated through standard Jacobian matrices layer by layer, without exploiting sparsity or skip links. The continuous-time version is Pontryagin's maximum principle ([Baydin et al.](https://arxiv.org/pdf/1502.05767), p. 14; [Griewank 2012](https://ftp.gwdg.de/pub/EMIS/journals/DMJDMV/vol-ismp/52_griewank-andreas-b.pdf), p. 398). Werbos later distinguished these: the backward recursion in time existed, but "derivative calculations at any time are based on classical forwards methods" ([Werbos 2004](https://www.werbos.com/AD2004.pdf), PDF p. 5, his account).
- **1970 / 1976, Linnainmaa.** Master's thesis (Finnish, Helsinki, 1970; not opened), then ["Taylor expansion of the accumulated rounding error"](https://papers.baulab.info/papers/also/Linnainmaa-1976.pdf), BIT 16:146-160. A computation is a sequence u_1, ..., u_N, each u_i = Q_i(u_j, u_k) of earlier ones (p. 147). The first-order coefficient of the output's rounding error with respect to the error made at u_p is the partial derivative of the output with respect to u_p (p. 149). **Algorithm T** (pp. 152-153) stores, for each operation, the operand indices and the two local partials; then sets C[N] ← 1, all else 0, reads the table in reverse, and does C[j] += C[p]·d_j, C[k] += C[p]·d_k. This is the adjoint recursion with accumulation, including reused storage cells. He says the storage "can be prohibitively large" (p. 146) and analyses ways to reduce it (graph reduction, p. 159). No neural networks, no optimisation; he "did not market his approach as a method for cheaply evaluating gradients" (Griewank p. 392). Griewank also credits Ostrowski and co-authors (1971, chemical process models) with finding and using it (p. 389; not opened).
- **1973, Bennett** foreshadowed checkpointing, in the context of reversible Turing machines (Griewank p. 389; not opened).
- **1974, Werbos,** Harvard PhD thesis ["Beyond Regression"](https://gwern.net/doc/ai/nn/1974-werbos.pdf). Defines the **ordered derivative**: the change in the target per change in variable i, holding all *earlier* variables fixed, in an ordered table of operations (PDF p. 49, page II-23). The method of "dynamic feedback" computes them from the top of the table downwards, summing over every later variable that uses x_i (PDF pp. 49-50; his example has a variable used three times). Purpose: fitting nonlinear and time-series models in the social sciences; he mentions that the allowed functions could include "model neurons" (PDF p. 48). His 2004 account: Harvard would not let neural networks be a major part, and "I put a few words into chapter 5" ([AD2004](https://www.werbos.com/AD2004.pdf), PDF p. 7). Schmidhuber calls it "preliminary, NN-specific discussion" (section 5.5.1 of the thesis; PDF p. 11 of the survey).
- **1980, Speelpenning,** PhD thesis, Illinois ([OSTI](https://www.osti.gov/servlets/purl/5254402)). A compiler (Jake) that takes a program for f and produces one for its gradient "in an amount of time equivalent to a constant number of function evaluations independent of n" (PDF p. 10, OCR). Baydin (p. 14) calls it the first implementation of reverse mode that was actually automatic on a general-purpose language.
- **1981-1982, Werbos** applied it to networks: "the first NN-specific application of efficient BP ... was described in 1981", hedged "to my knowledge" (Schmidhuber PDF p. 11). The paper usually cited is Werbos 1982, "Applications of advances in nonlinear sensitivity analysis" (not opened).
- **1983, Baur and Strassen,** ["The complexity of partial derivatives"](https://web.vu.lt/mif/s.jukna/tropical/Baur-Strassen.pdf), TCS 22:317-330 (received January 1982). Theorem 1: L(f, ∂f/∂x_1, ..., ∂f/∂x_n) ≤ 3 L(f), L counting nonscalar multiplications and divisions (abstract). Used for lower bounds and to show matrix inversion is not much harder than the determinant (pp. 317-318). [Morgenstern 1985](https://web.vu.lt/mif/s.jukna/tropical/morgenstern.pdf) gave the short constructive proof.
- **1985, Parker; Le Cun** independently (Schmidhuber PDF p. 11; not opened).
- **1986, Rumelhart, Hinton and Williams,** ["Learning representations by back-propagating errors"](https://doi.org/10.1038/323533a0), Nature 323:533-536, 9 October 1986. Layered sigmoid units, squared error, backward pass (eqs. 4-7), gradient descent with momentum (eqs. 8-9). What it showed: **hidden units learn useful features**, "which distinguishes back-propagation from earlier, simpler methods such as the perceptron-convergence procedure" (abstract). Evidence is in section 9.
- The name. Rosenblatt had used "back-propagating" for a different procedure (Werbos 2004, PDF p. 5, his account).
- **Rediscovery.** Griewank says he rediscovered reverse mode in 1987 (p. 390). Baydin (p. 14): the PDP group learned of Parker's work only after their own, and Werbos's was noticed through Parker.

Safe wording: "Reverse accumulation was published by Linnainmaa (1970 thesis, 1976 article) for rounding-error analysis, with related work in control theory and elsewhere; Werbos developed it for statistical models (1974) and later applied it to networks; Rumelhart, Hinton and Williams showed in 1986 that it learns internal representations." Do not write that anyone "invented backpropagation" without this qualification. Do not equate backpropagation with gradient descent: it computes the gradient; any optimiser can use it.

## 2. Programs as computational graphs

**Definition (ours, standard).** A *program* (straight-line program, Wengert list, tape) has inputs v_1, ..., v_d and computes, for i = d+1, ..., m,

v_i = φ_i(v_{Pa(i)}),

where Pa(i) ⊂ {1, ..., i−1} are the *parents* and φ_i is a differentiable elementary operation from a fixed library. The output v_m is scalar. The *computational graph* has a node per value and an edge j → i when j ∈ Pa(i). It is a directed acyclic graph, and the numbering is a topological order. The *consumers* (children) of i are Ch(i) = {j : i ∈ Pa(j)}. Parameters are inputs like any other. Nodes may be scalars, vectors or matrices; then ∂v_j/∂v_i is a Jacobian.

A loop or branch in the source code produces, for one input, one such straight-line program: the trace (Baydin p. 9; this is why AD handles control flow, pp. 3, 9). The derivative obtained is that of the branch taken.

Values that are used twice make the graph differ from a tree. "DAGs are not simply expression trees" (Griewank p. 395).

**The sum over paths.** ∂v_m/∂v_i = Σ over directed paths from i to m of the product of local partials along the path (Bauer's formula, Griewank p. 395). It is the second view of the main result, and the natural but wrong algorithm.

**Why expanding paths fails (ours).** Take s_0 = x and s_{k+1} = s_k + s_k, k = 0, ..., n−1. There are n additions and 2^n paths from x to s_n; for n = 30 that is 1,073,741,824 paths, against 30 operations. Each path contributes 1, and the sum is 2^n. The reverse sweep does 60 accumulations. Griewank (p. 395): direct use of Bauer's formula costs work proportional to the length of the fully expanded algebraic expression, which typically grows exponentially with depth.

Figure: `baydin-graph.webp`.

## 3. Forward and reverse accumulation

For f = f_K ∘ ... ∘ f_1 from R^n to R^m, the chain rule gives J_f = J_K J_{K−1} ⋯ J_1 ([Murphy, PML](https://probml.github.io/pml-book/book1.html), pp. 438-439, eqs. 13.23-13.24). Matrix multiplication is associative, so the product can be taken in either order at different cost.

- **Jacobian-vector product (JVP), forward mode.** J_f v = J_K(⋯(J_1 v)). Carry the tangent v̇_i = derivative of v_i along direction v, computed alongside v_i: v̇_i = Σ_{j∈Pa(i)} (∂v_i/∂v_j) v̇_j. One pass gives one column of J_f when v = e_j. n passes for the full Jacobian. No storage of past values beyond what the function itself needs.
- **Vector-Jacobian product (VJP), reverse mode.** u^⊤ J_f = ((u^⊤J_K)J_{K−1}⋯)J_1. Carry the adjoint v̄_i. One pass gives one row when u = e_i. m passes for the full Jacobian. Needs the forward values in reverse order.

So a gradient (m = 1) costs one reverse pass or n forward passes; a map with n = 1 and many outputs costs one forward pass or m reverse passes (Murphy pp. 439-440, Algorithms 13.1-13.2; Baydin pp. 9-13). Forward mode can be implemented with dual numbers (Baydin p. 11).

**Number (ours).** An MLP with 268,800 weights: forward mode would need 268,800 passes for the gradient; reverse needs one.

A VJP never forms the Jacobian. For an elementwise φ on R^n the Jacobian is diag φ'(z), n² entries, while the VJP is u ⊙ φ'(z), n multiplications (Murphy p. 443). For z = Wx the VJPs are W^⊤u (for x) and u x^⊤ (for W), Murphy p. 443.

The chain rule itself does not say which order to use. [Kakade and Lee](https://arxiv.org/pdf/1809.08530) (PDF p. 6) stress that reverse mode is not "a direct application of the chain rule" read left to right, and can be viewed as dynamic programming.

## 4. The adjoint recursion (main result)

**Meaning of the derivative.** v_m depends on v_i both directly and through later values. Define F_i(t) as the output obtained by keeping v_1, ..., v_{i−1} at their computed values, setting node i to t, and recomputing all later nodes. Write ∂v_m/∂v_i for F_i'(v_i). This is Werbos's ordered derivative (thesis PDF p. 49). It differs from the partial derivative of a single formula, which holds *all* other arguments fixed. Say this; it is the step students miss.

**Theorem.** Let each φ_i be differentiable at its arguments. Set v̄_m = 1 and, for i = m−1, ..., 1,

v̄_i = Σ_{j∈Ch(i)} v̄_j ∂φ_j/∂v_i.   (1)

Then v̄_i = ∂v_m/∂v_i for all i. In particular (v̄_1, ..., v̄_d) is the gradient. (For a node used in two argument slots of one operation, as in v·v, ∂φ_j/∂v_i is the sum over the slots. For vector nodes, v̄_i is a vector of the shape of v_i and each term is a VJP.)

**Proof (ours, complete).** F_m(t) = t, so the claim holds at m. Fix i < m. Change v_i to v_i + ε, recompute, and let δ_j be the resulting change in node j. By differentiability, taking j = i+1, ..., m in turn, δ_j = [i ∈ Pa(j)] (∂φ_j/∂v_i) ε + Σ_{k∈Pa(j), k>i} (∂φ_j/∂v_k) δ_k + o(ε). The equations for δ_{i+1}, ..., δ_m form a unit triangular linear system δ = ε a + L δ + o(ε), with a_j = ∂φ_j/∂v_i and L_{jk} = ∂φ_j/∂v_k. Hence δ = (I−L)^{−1} a ε + o(ε), and ∂v_m/∂v_i = e_m^⊤(I−L)^{−1}a. Put r^⊤ = e_m^⊤(I−L)^{−1}. Then r solves r = e_m + L^⊤ r, that is r_j = [j = m] + Σ_{k∈Ch(j)} r_k ∂φ_k/∂v_j, which is (1) restricted to j > i. Both r_j and v̄_j are fixed by this recursion from the value 1 at m, so r_j = v̄_j. So ∂v_m/∂v_i = Σ_j v̄_j a_j, the right side of (1). ∎

**One-line reading (ours, a second view).** The adjoint vector is the solution of the triangular system (I − L)^⊤ v̄ = e_m. Forward mode solves (I − L) by forward substitution with one right-hand side per input; reverse mode solves the transposed system by back substitution with one right-hand side per output. Expanding (I − L)^{−1} = I + L + L² + ⋯ (L is nilpotent) gives the sum over paths.

**Lagrangian view (optional).** For m = 1 the v̄_i are Lagrange multipliers of the constraints v_i − φ_i = 0 (Griewank pp. 397-398).

**Algorithm (incremental form, Griewank p. 395).**

```text
forward:  for i = d+1..m:  v_i = phi_i(parents); record i
          vbar[:] = 0; vbar[m] = 1
backward: for i = m..d+1:  for j in Pa(i):  vbar[j] += vbar[i] * dphi_i/dv_j
```

When node i is processed, all its consumers have already added their contributions, because they have larger indices. The `+=` is the whole treatment of shared values. Writing `=` keeps only one consumer's contribution. The same statement is Linnainmaa's step T5 and Murphy's eq. 13.67 (p. 445).

### Worked graph (ours, checked by script)

f(x, y) = (xy)(xy + x), at x = 2, y = 3. Both x and the product are shared.

| node | operation | value | adjoint v̄ (reverse order) | tangent for ẋ=1 | tangent for ẏ=1 |
|---|---|---|---|---|---|
| v1 = x | input | 2 | v3 gives 42, v4 gives 6: **48** | 1 | 0 |
| v2 = y | input | 3 | v3 gives **28** | 0 | 1 |
| v3 = v1·v2 | product | 6 | v5 gives 8, v4 gives 6: **14** | 3 | 2 |
| v4 = v3+v1 | sum | 8 | v5 gives **6** | 4 | 2 |
| v5 = v3·v4 | product | 48 | **1** | 48 | 28 |

Check: f = x²y² + x²y, ∂f/∂x = 2xy² + 2xy = 36 + 12 = 48, ∂f/∂y = 2x²y + x² = 24 + 4 = 28. Central differences with h = 10⁻⁵ give 48.000000 and 28.000000.

- Forward mode needs two passes (last two columns) for what one reverse pass gives.
- Three paths from x to the output: x→v3→v5 contributes 8·3 = 24; x→v3→v4→v5 contributes 6·1·3 = 18; x→v4→v5 contributes 6·1 = 6; total 48.
- **The overwrite bug.** If v3's adjoint is assigned, so that only the v4 contribution (processed last) survives, v̄3 = 6 and the "gradient" is (24, 12) instead of (48, 28). No error is raised.

Script (ran; output matched the table):

```python
x, y = 2.0, 3.0
v3 = x*y; v4 = v3 + x; v5 = v3*v4
b = {1:0., 2:0., 3:0., 4:0., 5:1.}
b[3] += b[5]*v4; b[4] += b[5]*v3      # v5 = v3*v4
b[3] += b[4];    b[1] += b[4]         # v4 = v3+v1
b[1] += b[3]*y;  b[2] += b[3]*x       # v3 = v1*v2
assert (b[1], b[2], b[3], b[4]) == (48, 28, 14, 6)
```

## 5. Backpropagation in a multilayer network

Rows are examples, last axis features (`book/notation.md`). B examples, H_0 = X of shape B×n_0, weights W_l of shape n_l×n_{l−1}, bias b_l ∈ R^{n_l}.

Forward: Z_l = H_{l−1} W_l^⊤ + 1 b_l^⊤ (B×n_l), H_l = φ(Z_l). The loss L is a scalar function of Z_K and the targets.

Backward, with Δ_l = ∂L/∂Z_l (B×n_l):

- Δ_K = ∂L/∂Z_K. For mean cross-entropy, Δ_K = (softmax(Z_K) − Y)/B with Y one-hot (Murphy pp. 442-443 for one example).
- ∂L/∂W_l = Δ_l^⊤ H_{l−1} = Σ_b δ_{l,b} h_{l−1,b}^⊤ (n_l×n_{l−1}): **a sum of B outer products**, error at the output of the layer times activation at its input.
- ∂L/∂b_l = Δ_l^⊤ 1.
- ∂L/∂H_{l−1} = Δ_l W_l (B×n_{l−1}).
- Δ_{l−1} = (Δ_l W_l) ⊙ φ'(Z_{l−1}).

Ours; checked against PyTorch autograd for a two-layer tanh network with softmax loss. These are the rows-first form of the RHW equations: their ∂E/∂w_ji = (∂E/∂x_j) y_i (eq. 6) is the outer product, and ∂E/∂y_i = Σ_j (∂E/∂x_j) w_ji (eq. 7) is the sum over consumers, which is (1) for a unit that feeds many units. Bishop, PRML §5.3 pp. 242-247, gives the per-unit version with "δ's" (eqs. 5.65-5.67).

**What must be saved:** H_{l−1} (for the weight gradient) and whatever φ' needs (Z_l or H_l; for tanh, φ' = 1 − H_l²).

**Count (from `gradients` pack §2.5, ours there).** Widths 784-256-256-10, one example, multiplications: forward 268,800; Δ recursion 68,096; outer products 268,800; total 605,696 ≈ 2.25 × forward. Bound 3×. With the input gradient also computed (784·256 more) the total is 806,400 = 3× exactly: a matrix product has one backward product per input, so ω = 3 in multiplications.

Weights shared between positions (convolutions, recurrent nets) are the shared-node case: their gradient is the sum over uses. RHW handle recurrent nets by unrolling and averaging the gradient over corresponding weights (p. 535, Fig. 5), and note that the history of states must then be stored.

`initialisation` owns how large these products of Jacobians become (vanishing and exploding); link, do not repeat.

## 6. Operation count

**Theorem.** Suppose each elementary operation φ_i has a backward rule, computing all the terms v̄_i ∂φ_i/∂v_j and adding them to v̄_j, whose cost is at most (ω−1)·cost(φ_i). Then value and full gradient together cost at most ω · cost(f), for any number of inputs d.

**Proof.** The sweep applies each operation's rule exactly once. Sum: forward C plus backward ≤ (ω−1)C. ∎

**Explicit constant for arithmetic (ours, matching Morgenstern's).** All adjoints start at zero and every contribution is one addition or subtraction.

| operation | backward statements | extra ×,÷ | extra ops | total with forward, all ops / forward op | ×,÷ ratio |
|---|---|---|---|---|---|
| v = a + b, a − b | ā += v̄; b̄ ±= v̄ | 0 | 2 | 3 | — |
| v = c·a (constant c) | ā += c·v̄ | 1 | 2 | 3 | 2 (nonscalar: free) |
| v = a·b | ā += v̄·b; b̄ += v̄·a | 2 | 4 | 5 | 3 |
| v = a/b | t = v̄/b; ā += t; b̄ −= t·v | 2 | 4 | 5 | 3 |

So ω = 5 counting all operations and ω = 3 counting multiplications and divisions. Addition of a constant and negation are cheaper still.

**Published statements** ([Morgenstern 1985](https://web.vu.lt/mif/s.jukna/tropical/morgenstern.pdf), pp. 1-2 of the file): essential (nonscalar) multiplications/divisions ≤ 3×; all multiplications/divisions ≤ 3×; essential operations ≤ 5×; all operations ≤ 5×. "Those inequalities are independent of the number n of variables." Baur-Strassen Theorem 1 is the nonscalar 3. Kakade and Lee Theorem 2.1 quotes 5 with additions and multiplications at unit cost. Griewank p. 396: exactly 3 in multiplications for polynomial programs. Baydin p. 13: c < 6, typically 2-3. Kaltofen's [workshop summary](https://kaltofen.math.ncsu.edu/bibliography/93/Ka93_diff.pdf) says the derivative circuit has at most 4× the nodes. **Always say what is counted.**

Functions such as exp, log, sin, tanh have constants of their own, fixed by the library (Griewank p. 396: "for a fixed library Φ there is a common constant ω"). For exp and tanh the backward rule reuses the forward value.

The count is arithmetic only. It ignores memory traffic, which dominates in some programs (Griewank p. 396: actual runtime ratios "may be significantly larger due to various overheads").

**Jacobians are not cheap.** For m outputs, m reverse passes: cost ≤ mω·cost(f) (Griewank p. 396). The dependence on m cannot be removed in general: F(x) = b sin(a^⊤x) with a ∈ R^n, b ∈ R^m costs about n+m multiplications, while its Jacobian has n·m distinct entries (p. 396). `gradients` owns the finite-difference comparison; cite its number (268,801 forward runs against about 3).

Appendix material: finding the cheapest order to accumulate a full Jacobian on a general graph is NP-hard (Naumann 2006, reported by Griewank p. 395; not opened). Forward and reverse are only the two extreme orders.

## 7. Memory and checkpointing

**Why.** Rule (1) for v = a·b needs a and b during the backward pass, in the reverse of the order they were computed. The simplest method stores every intermediate on a stack. Memory then grows like the number of operations: MEM(∇f) ∼ OPS(f) (Griewank pp. 396-397; Linnainmaa p. 146 already). Only values some backward rule needs must be kept: sums need none.

Figure: `werbos-table.webp` shows a table of operations, the ancestor of the tape.

**Recompute everything (the tempting other extreme, from the old chapter).** n = 16 layers, store only the input: the backward pass needs 15 + 14 + ⋯ + 0 = 120 extra layer evaluations, n(n−1)/2 in general.

**Segments (Chen et al. 2016).** [Chen, Xu, Zhang and Guestrin](https://arxiv.org/pdf/1604.06174). Algorithm 1 (PDF pp. 4-5): split a chain into k segments; in the forward pass store only each segment's input; in the backward pass, segment by segment from the last, rerun it storing its inside, backpropagate through it, free it. Memory (their eq. 1): max over segments of the segment cost + O(k) = O(n/k) + O(k). With k = √n: **O(√n)**, for one extra forward pass (each layer is rerun once, whatever k).

**Exact count (ours; same as the old chapter).** n equal layers, k equal segments, counting stored layer inputs: m(k) = k + n/k − 1, minimised at k = √n, value 2√n − 1. n = 16: 7 instead of 16. n = 36: 11. n = 100: 19. (Script: minimum over divisors k.)

**Proof sketch.** At the start of backward on the last segment: k boundary inputs plus n/k − 1 recomputed inside. Earlier segments hold fewer boundaries. Minimise k + n/k: derivative 1 − n/k² = 0. ∎

**Time.** With backward costing twice forward for matrix layers (one product for the input gradient, one for the weights), plain training is 1 + 2 = 3 forward units, checkpointed is 4: +33%. Ours, measured below: +35-37%. Chen reports about 30% (§5.4, PDF p. 10, Fig. 7).

**Unequal layers.** √n assumes equal memory per layer. Otherwise choose boundaries by a budget: Chen's Algorithm 3 (PDF p. 7) greedily cuts when accumulated output size exceeds B and searches over B. Also drop cheap results (activations, batch norm) and keep expensive ones (convolutions) (§4.2). Cut where the stored tensor is small: in a transformer, between blocks.

**Measured in the paper.** 1,000-layer ResNet on ImageNet, batch 32: feature-map memory from 48 GB to 7 GB (abstract). Fig. 5 (PDF p. 9): under optimised but non-checkpointed plans memory stays linear in depth; the sublinear plan does not. LSTMs: more than 4× reduction over the optimised plan (§5.3). Figure: `chen-memory.webp`. The 48 GB figure is from static allocation planning of feature maps, not total GPU memory.

Checkpointing changes neither weights, gradients nor optimiser state, and gives the same gradient if the rerun computes the same numbers (dropout masks must be replayed).

**Appendix: logarithmic checkpointing.** Apply the scheme recursively to each segment. Chen §4.4 (PDF p. 7): g(n) = k + g(n/(k+1)), so g(n) = k log_{k+1} n; with k = 1, O(log n) memory for O(n log n) forward work. Griewank p. 397: in general programs one can have both memory and time ratios growing like log(OPS(f)). For a fixed memory budget, dynamic programming gives the optimal schedule: [Gruslys et al. 2016](https://arxiv.org/pdf/1606.03401), 95% memory saved on sequences of length 1,000 for 33% more time per iteration (PDF p. 5, assuming a backward step costs twice a forward one). The classical implementation is Griewank and Walther's `revolve` (2000; not opened).

Reversible layers (RevNet) are the other route: see `gradients` pack §2.6.

## 8. Automatic differentiation systems

AD is neither symbolic nor numerical differentiation: it applies the exact rules to values as the program runs (Baydin pp. 3-8). Symbolic differentiation suffers "expression swell" (Table 1, p. 8); finite differences suffer truncation and rounding error and cost O(n) evaluations.

**Two implementation families** (Baydin §5, pp. 23-26; Table 5 surveys tools):

| | operator overloading / tracing ("tape") | source transformation |
|---|---|---|
| how | record each operation as it runs, then play the record backwards | a preprocessor or compiler reads the source and emits derivative code |
| examples | ADOL-C, PyTorch autograd | Tapenade, the early Fortran preprocessors, Speelpenning's Jake |
| control flow | free: the trace contains the branch taken | must be translated |
| cost | bookkeeping at run time | can optimise ahead of time |

Define-then-run against define-by-run: TensorFlow 1 built the graph ahead; TensorFlow eager, JAX and PyTorch trace execution (Murphy p. 446). [PyTorch autograd notes](https://docs.pytorch.org/docs/stable/notes/autograd.html): "the graph is recreated from scratch at every iteration"; operations save the tensors their backward needs; in-place operations are discouraged because they "can potentially overwrite values required to compute gradients", and a version counter raises an error when they do.

**Custom rules.** A system differentiates the program it is given, which may be a numerically bad derivative. [JAX documentation](https://docs.jax.dev/en/latest/notebooks/Custom_derivative_rules_for_Python_code.html): for log1pexp(x) = log(1 + e^x), `grad` at x = 100 returns `nan`, though the derivative e^x/(1+e^x) = 1 − 1/(1+e^x) is near 1. `custom_jvp` / `custom_vjp` let the user supply the stable form, or a rule for a solver or clipping.

**Hessian-vector products.** ∇²f(w) v = ∇_w (∇f(w)·v): differentiate the scalar g(w)·v, where g is the program for the gradient. By section 6 applied twice this costs a constant multiple of f, though forming the Hessian needs d such products. Griewank p. 391; Pearlmutter 1994 (not opened) via Baydin §4.1. `curvature` owns their use. Higher derivatives in general are not cheap: Morgenstern's note shows a cheap bound for all second derivatives would imply O(n²) matrix multiplication (p. 2).

**What AD does not give.** It returns the derivative of the program. At kinks this need not be a derivative or subgradient of the function; `gradients` owns that story (pack §2.7).

## 9. Evidence

**Gradient against forward time, published.** [Baydin](https://arxiv.org/pdf/1502.05767) Table 4, p. 15 (Helmholtz free energy, DiffSharp 0.5.7, one CPU, mean of 1,000 runs), time relative to f at the same n:

| n | 1 | 8 | 15 | 22 | 29 | 36 | 43 | 50 |
|---|---|---|---|---|---|---|---|---|
| reverse AD | 1.52 | 2.16 | 2.16 | 2.31 | 2.16 | 2.07 | 1.99 | 1.96 |
| forward AD | 1.34 | 2.66 | 3.55 | 4.54 | 4.77 | 5.59 | 6.40 | 7.69 |
| central differences | 1.08 | 6.93 | 12.17 | 17.15 | 19.87 | 23.64 | 25.67 | 28.63 |

Reverse stays near 2; the others grow. Figure: `baydin-time.webp`. The `gradients` pack §2.5 also reports typical practical factors of 5-10 (Hascoët 2014) and 2.2-4.4 on MNIST models, from [Baydin et al. 2022](https://arxiv.org/pdf/2202.08587) §2.3.

**Our measurement (ours; one laptop, CPU only).** 16 layers of `Linear(1024,1024)` + tanh, batch 256, float32, PyTorch 2.15.0, 8 threads, AMD Ryzen 7 7840HS, median of 15 runs, repeated twice. The machine was loaded (load average about 6-10), so treat times as ratios only.

| | time | relative to forward | tensors saved for backward |
|---|---|---|---|
| forward, no gradient | 117 / 113 ms | 1 | — |
| forward + backward | 341 / 332 ms | 2.92 / 2.93 | 17,825,792 bytes = 17 activation tables |
| checkpointed, 4 segments | 460 / 454 ms | 3.94 / 4.01 | 5,242,880 bytes = 5 tables |

The ratios agree with 3 and 4 from the matrix-product count. One table is 256·1024·4 bytes = 1 MiB. "Saved" counts non-parameter tensors held after the forward pass, measured with `saved_tensors_hooks`; it is not peak memory (replaying a segment adds its inside, and gradients and weights are excluded).

Script core:

```python
def run(net, x, k=None):
    h = x
    if k is None:
        for layer in net: h = layer(h)
    else:
        for i in range(0, len(net), k):
            def seg(z, part=net[i:i+k]):
                for layer in part: z = layer(z)
                return z
            h = checkpoint(seg, h, use_reentrant=False)
    return h.square().mean()
```

**Gradient check (ours).** A 3-layer width-8 tanh net in float64, directional derivative along a random unit v in the first weight matrix, relative error against autograd:

| h | 10⁻¹ | 10⁻² | 10⁻³ | 10⁻⁵ | 10⁻⁸ | 10⁻¹⁰ | 10⁻¹² |
|---|---|---|---|---|---|---|---|
| central | 2.0e-3 | 2.0e-5 | 2.0e-7 | 6.6e-11 | 6.5e-8 | 2.6e-6 | 9.6e-5 |
| forward | 4.9e-2 | 5.1e-3 | 5.1e-4 | 5.1e-6 | 6.5e-8 | 2.6e-6 | 4.1e-4 |

Central error falls as h² then rounding takes over. Bishop (p. 246, eqs. 5.68-5.69) recommends exactly this test for implementations. PyTorch's [`gradcheck`](https://docs.pytorch.org/docs/stable/notes/gradcheck.html) uses central differences and expects double precision. `gradients` owns the error analysis; here one sentence and a pointer.

**Representations (1986).** Symmetry task: inputs of length 6 (64 patterns), two hidden units suffice; learning took 1,425 sweeps, ε = 0.1, momentum 0.9 (RHW Fig. 1, p. 534). The learned weights are antisymmetric about the middle in ratio 1:2:4, so symmetric inputs cancel. Family trees: trained on 100 of 104 triples, generalised correctly to the other four; hidden units encode nationality, generation, family branch (p. 535, Figs. 2-4). Small tasks; four held-out cases are a demonstration, not a measurement of generalisation. Figure: `rhw-symmetry.webp`. The authors also say gradient descent is not guaranteed to find a global minimum, though they "very rarely" met bad ones (p. 535).

## 10. Limits

- **Discrete choices.** argmax, sampling a token, rounding: the derivative is zero almost everywhere or undefined. Surrogates (straight-through, score-function estimators) are other estimators, not backprop. Link to quantisation and policy gradients.
- **Kinks.** Owned by `gradients`: ReLU at 0, and programs where AD returns a wrong value at a point. One paragraph and a link.
- **Exact but useless gradients.** Long products vanish or explode; `initialisation`, `lstm`, `residual` own it.
- **Truncated recurrences.** Backpropagation through time over T steps stores T states. Truncating to windows saves memory but drops long-range terms: the estimate is **biased**, and [Tallec and Ollivier 2017](https://arxiv.org/pdf/1705.08209) report that it can diverge "even in simple situations and even with large truncation lengths" (PDF p. 2, Fig. 3). Their ARTBP uses random truncation lengths with compensating factors to restore unbiasedness, at the price of variance.
- **Biological plausibility.** The backward pass multiplies errors by W^⊤, the transpose of the forward weights, which needs "weight transport" (the RHW letter itself says it "is not a plausible model of learning in brains", p. 536). [Lillicrap et al.](https://arxiv.org/pdf/1411.0247) replaced W^⊤ by a fixed random matrix B ("feedback alignment"); on MNIST their three-layer network reached 2.1% test error against 2.4% for backprop (PDF p. 4, n = 20). The forward weights drift so that the two signals agree. It did **not** scale: [Akrout et al. 2019](https://arxiv.org/pdf/1904.05391) state it "performs poorly on hard visual-recognition tasks" (abstract), and propose learning the feedback weights. Published version of Lillicrap: Nature Communications 2016, doi 10.1038/ncomms13276 (we read the 2014 arXiv v1).
- **Memory** grows with program length (section 7); the trade is compute.
- **Parallelism.** The backward pass must follow the reverse of the dependency order, so layer l waits for l+1. (Ours, standard.)

## Appendix material

### A. Convolution VJP (ours; checked against autograd)

1-D, valid cross-correlation y_i = Σ_k w_k x_{i+k}. Then x̄_j = Σ_k w_k ȳ_{j−k} (terms with valid index), a full convolution of ȳ with the flipped-back kernel; and w̄_k = Σ_i ȳ_i x_{i+k}, a correlation of the input with the incoming adjoint. Read it as: every place an input was used sends a contribution back, and a shared weight sums over all positions.

### B. Normalisation VJP (ours; checked against autograd)

z = (x − μ)/s over d entries, μ = mean(x), s² = mean((x−μ)²) + ε. Given z̄:

x̄ = (1/s) [ z̄ − mean(z̄)·1 − z · mean(z̄ ⊙ z) ].

Three terms: direct, through μ, through s. Layer norm applies it along features; batch norm along the batch for each feature in training, so one example's gradient depends on the others. Learned scale and shift are ordinary product and sum nodes.

### C. Implicit differentiation

If x*(θ) solves F(x, θ) = 0 with ∂_x F invertible at the solution, then ∂x*/∂θ = −(∂_x F)^{−1} ∂_θ F (implicit function theorem). The VJP with v̄: solve (∂_x F)^⊤ u = v̄, then θ̄ = −(∂_θ F)^⊤ u. Only VJPs of F at the solution are needed, so solver iterations are not stored. [Blondel et al. 2021](https://arxiv.org/pdf/2105.15183) (§2, PDF pp. 1-3) automate this in JAX; the alternative, unrolling the solver, costs reverse-mode memory linear in the number of iterations (PDF p. 2). The formula assumes the solver converged; they bound the error when it did not.

### D. Also

Logarithmic checkpointing (section 7). NP-hardness of optimal accumulation (section 6).

## Variants, one table (for the chapter)

| Method | Gives | Time | Memory | Fails when |
|---|---|---|---|---|
| Finite differences | approximate gradient | d+1 (or 2d) evaluations | as f | d large; step size choice |
| Symbolic, expanded | exact formula | can grow exponentially | large expressions | shared subexpressions |
| Forward mode | exact JVP | per input direction, constant × f | about as f | many inputs |
| Reverse mode | exact VJP | ≤ ω × f per output | grows with operations | many outputs; long programs |
| Reverse + checkpointing | same | about +1 forward | O(√n) | non-deterministic replay |
| Implicit differentiation | derivative of a solution | a linear solve | no iterates | solver not converged |

## 11. What must survive from the old material

- **No old `backprop.mdx`, no interactive figure.**
- `book/chapters/gradients.mdx` ends a section by posing this chapter's question ("Computing all those derivatives without a separate experiment for each weight is the question that leads to backpropagation"). Answer it at the opening.
- `book/chapters/checkpointing.mdx` exists (tier 6 in `graph.ts`), with section ids `kept`, `segments`, `blocks`, `limits`. `book/exercises/backprop.yaml` (`checkpointing`) places a prompt after `segments`: "You have 36 equal layers. How many groups give the smallest peak..." answer "6 groups ... 11 in total instead of 36", with recall items on `segments` and `blocks`. `checks/checkpointing.py` asserts the block-replay code, m(k) for n = 16, 100, and the numbers 7, 16, 120, 19. The old plan lists `checkpointing` as a satellite of this chapter: **do not delete or rename that page's ids**. This chapter gives the √n argument and links there for the ViT memory estimate (64×197×768 float16 ≈ 19 MB per table, about 4.6 GB saved without checkpointing against about 0.6 GB with it, using the Scaling Book's 20 tables per block; the pack did not reopen that source), transformer block placement, and the dropout trap.
- There is no `chain.mdx`. So matrix chain rule, JVP and VJP belong here (sections 3-4). The old plan table also lists `chain` under `gradients`: assigned here as the entry says, and the coordinator should remove it from `gradients`.
- `book/notation.md`: B batch size; do not use d for both model width and input count without saying so. This pack uses d for the number of inputs only in sections 2 and 6.
- Exercises: leave A0, A1, Data unsolved.

**Check-yourself ideas (ours).** (1) A weight matrix is used twice (tied embeddings): what is its gradient? (2) Adjoint of s = Σ_i x_i followed by y = x ⊙ s, using the graph rule. (3) A program has 1 input and 10⁶ outputs: which mode? (4) Which values does the backward pass of `x + y`, `x * y`, `exp(x)` need? (5) Use (1) on a fixed point or on a residual block x + F(x): the adjoint is x̄ = ȳ + J_F^⊤ȳ.

## 12. Open points, resolved

| Point | Resolution |
|---|---|
| Credit | Section 1. Real copies of Linnainmaa 1976, Werbos 1974 and Baur-Strassen 1983 were obtained and opened. |
| rhw86 text layer | Read from page images (all four PDF pages). The letter starts on p. 533. |
| ω | Section 6: 3 (×,÷) and 5 (all) for arithmetic; state the set. |
| √n | Equal layers in a chain (section 7). |
| `+=` and gradient descent | Section 4 example; section 1 wording. |

## 13. Figures (`public/figures/backprop/`)

| file | caption to use | source |
|---|---|---|
| `baydin-graph.webp` | The graph of f(x1,x2) = ln x1 + x1x2 − sin x2. Nodes v−1 and v0 each have two consumers, so their adjoints are sums of two terms. Their v−1, v0 are our inputs. | Baydin et al., Fig. 4, p. 9 |
| `werbos-table.webp` | A formula broken into a table of operations, each with the addresses of its operands. Sweeping it from top to bottom gives all derivatives. | Werbos 1974, Table II-1, page II-21 |
| `rhw-symmetry.webp` | A network that learned to detect mirror symmetry: weights (on arcs) opposite in sign about the middle, ratios about 1:2:4. | Rumelhart, Hinton, Williams 1986, Fig. 1, p. 534 |
| `baydin-time.webp` | Time to evaluate a function and its gradient as the number of variables n grows: linear scale above, log below. Reverse AD (down triangles) stays at about twice the function (squares); differences (diamonds) do not. | Baydin et al., Fig. 5, p. 16 |
| `chen-memory.webp` | Feature-map memory of ResNets against depth, log-log. Optimised allocation still grows linearly; the segment plan grows far more slowly. | Chen et al. 2016, Fig. 5a, PDF p. 9 |

All under 80 KB. The Werbos table has small subscripts in its first column; check at 390 px.

## 14. Not opened or not verified

- **Not opened:** Linnainmaa's 1970 thesis; Ostrowski et al. 1971; Bennett 1973; Kelley 1960, Bryson 1961, Bryson and Ho 1969, Dreyfus 1962/1973; Werbos 1981/1982; Parker 1985; LeCun 1985; Naumann; Pearlmutter 1994; Hascoët 2014; `revolve`.
- **Broken saved files:** `library/papers/linnainmaa76`, `werbos-roots`, `baur-strassen83`, `baur-strassen` hold error pages. Use `linnainmaa76-scan`, `werbos74`, `werbos-ad2004`, `baur-strassen83-jukna`, `morgenstern85`. `baur-strassen83-oa` is a captcha page. `werbos-roots` meant the 1994 Wiley book *The Roots of Backpropagation*, not opened.
- Linnainmaa's and Baur-Strassen's copies are third-party hosted scans; the Baur-Strassen body after p. 320 was not read.
- Werbos 1974: read the table of contents and pp. II-21 to II-24 only. "Section 5.5.1" network remarks are taken from Schmidhuber, not read.
- Speelpenning: OCR, only a few pages read.
- Murphy's page numbers are those of the 2025 online version (13.3 at pp. 438-446), not the entry's "468-476", which are PDF pages. Bishop's "261-268" are likewise PDF pages: printed pp. 241-248, efficiency p. 246.
- Other folders: `library/papers/{griewank-who, baydin-ad, rhw86, chen-sublinear, gruslys16, schmidhuber15, speelpenning80, kakade-lee, kaltofen93, lillicrap16, akrout19, tallec17, blondel-implicit, pytorch-autograd-docs, pytorch-gradcheck, jax-custom}`; books `pml-book`, `bishop`.
