# Source pack: `mlp` (MLPs as learned features)

"Ours" marks a computation or short proof made for this pack. None is new mathematics. Page numbers are printed pages, with PDF pages where they differ. Symbols follow `book/notation.md`: an example is a row.

## 0. Assignment

- Short basics page on the TinyCLIP path. Aim for about 800 words. `src/graph.ts:98` marks the node `full`; the owner's request for a short page wins here. No graph edit is made by this pack.
- Title "MLPs as learned features". Question "Why add hidden layers to a linear model?"
- Needs (keep): `matmul`, `shapes`, `linear`. There is no `book/chapters/mlp.mdx` yet and no `mlp` text in `book/exercises/mlp.yaml`, so no section ids to preserve.
- Incoming links (keep): `kernels` ("A kernel fixes the features in advance. A network learns them."), `ntk` ("A very wide network under one scaling trains like a kernel method and learns no features."). `kernels.mdx:412` links here.
- Later users include `backprop`, `activations`, `initialisation`, `residual`, `transformer-mlp`.
- Boundaries: `transformer-mlp`/`block` own the per-token MLP, width 4d and gating. `initialisation` owns signal and gradient scale with depth. `backprop` owns derivatives. `activations` owns saturation and the choice of activation. `ntk` owns the wide-network limit.

**Core statement (suggested).** > **The MLP.** An MLP alternates learned affine maps with a fixed elementwise nonlinearity, so that the final affine readout acts on features that were themselves learned.

The graph's summary says hidden layers express what "a single linear map cannot". Say "affine" in the chapter, since biases are present.

## 1. From a linear model to learned features (`#features`)

- A linear model with fixed features computes a weighted sum of basis functions chosen before training. A network makes the basis functions parametric and trains them with the output weights ([Bishop 2006](https://www.microsoft.com/en-us/research/uploads/prod/2006/01/Bishop-Pattern-Recognition-and-Machine-Learning-2006.pdf), 5.1, pp. 227-228, PDF 247-248).
- Definitions, one hidden layer, x in R^{1×d}, hidden width m, output width k:

  z = phi(x W_1 + b_1),   y = z W_2 + b_2,

  W_1 in R^{d×m}, b_1 in R^{1×m}, W_2 in R^{m×k}, b_2 in R^{1×k}. phi acts on each entry separately. For a batch, X is B×d, Z is B×m, Y is B×k, and the biases broadcast over rows.
- Names: z is the hidden features, the last affine map is the readout. A sigmoid or softmax after it is the output link and belongs with the loss (Bishop p. 228).
- Parameter count (ours): (d+1)m + (m+1)k. For d=2, m=2, k=1 it is 9.
- "Elementwise" mixes no coordinates. All mixing is done by the matrices.
- Name and counting: "multilayer perceptron" is historical. A perceptron uses a step function, an MLP trained by gradients uses a differentiable or piecewise differentiable phi (Bishop p. 229, PDF 249; ReLU has no derivative at 0). Bishop calls one hidden layer a "two-layer" network, counting weight layers (p. 229).

## 2. Composition of affine maps (`#affine`)

**Proposition (standard; Bishop p. 229, PDF 249).** Without phi the hidden layer adds no functions:

(x W_1 + b_1) W_2 + b_2 = x (W_1 W_2) + (b_1 W_2 + b_2).

By induction this holds at any depth. The product has rank at most min(d, m, k), so a narrow linear hidden layer can express *fewer* maps than one affine layer (Bishop p. 229). Appendix-level aside: deep linear networks still have different training dynamics from a linear model (not sourced here; omit unless sourced).

**XOR (the one example).** Inputs (0,0), (1,0), (0,1), (1,1), targets 0, 1, 1, 0.

*No affine f fits it (ours).* Every affine f satisfies f(1,1) - f(1,0) - f(0,1) + f(0,0) = 0. The targets give 0 - 1 - 1 + 0 = -2.

*Best least-squares affine fit* is the constant 1/2 (w = 0, b = 1/2), with mean squared error 1/4 ([Goodfellow, Bengio, Courville 2016](https://www.deeplearningbook.org/contents/mlp.html), 6.1).

*A thresholded readout fails too (ours).* Class 1 iff f(x) > 0 needs f(1,0) > 0, f(0,1) > 0, f(0,0) <= 0, f(1,1) <= 0. The first two give a positive value of f(1,0)+f(0,1), the last two a non-positive value of f(0,0)+f(1,1), and affinity makes these sums equal. So a sigmoid output does not help. [Murphy 2022](https://probml.github.io/pml-book/book1.html), 13.2.1, p. 427 (PDF 457), states the non-separability and credits the example to Minsky and Papert's *Perceptrons* (1969), p. 426.

## 3. An elementwise nonlinearity (`#hidden`)

Weights from Goodfellow et al. 6.1 (rewritten in row form): phi = ReLU, W_1 = [[1,1],[1,1]], b_1 = (0,-1), W_2 = (1,-2)^T, b_2 = 0. So z_1 = ReLU(x_1+x_2), z_2 = ReLU(x_1+x_2-1), y = z_1 - 2 z_2.

| x | x W_1 + b_1 | z | y | same weights, no ReLU |
|---|---|---|---|---|
| (0,0) | (0,-1) | (0,0) | 0 | 2 |
| (1,0) | (1,0) | (1,0) | 1 | 1 |
| (0,1) | (1,0) | (1,0) | 1 | 1 |
| (1,1) | (2,1) | (2,1) | 0 | 0 |

The last column is 2 - x_1 - x_2, affine as section 2 says. ReLU changes only one entry, z_2 at (0,0), from -1 to 0 (ours).

In z coordinates the two positive inputs coincide at (1,0), and the line z_1 - 2 z_2 = 1/2 separates the classes. The readout is still affine; the features changed.

**Figure** (ours, original, no licence gap):

`<figure><img src="figures/mlp/xor-features.webp" alt="Left: the four XOR inputs, with the classes on opposite diagonals. Right: in hidden coordinates the two class-1 inputs coincide and a line separates them from class 0." /><figcaption>No line separates the classes in the input x. In the hidden features z the line z_1 - 2 z_2 = 1/2 does. Weights from Goodfellow, Bengio and Courville (2016), section 6.1; drawing ours.</figcaption></figure>`

**Assumption to state.** These weights were chosen by hand. The example shows that the function is representable, not that training finds it. Learning uses the gradient, computed as in `backprop`.

## 4. Representation, training and limits (`#limits`)

- **Universal approximation.** A network with one hidden layer and a linear output can approximate any continuous function on a compact domain uniformly to any accuracy, given enough hidden units, for a wide range of activations, polynomials excluded ([Bishop](https://www.microsoft.com/en-us/research/uploads/prod/2006/01/Bishop-Pattern-Recognition-and-Machine-Learning-2006.pdf) p. 230, PDF 250). Classical papers: Cybenko 1989, Hornik, Stinchcombe and White 1989, Hornik 1991 ([Murphy](https://probml.github.io/pml-book/book1.html) 13.2.5, p. 434, PDF 464).
- Why polynomials are excluded (ours): at fixed depth, a degree-r polynomial phi gives outputs of bounded degree, so width adds no degree.
- What it does not say (Bishop p. 230): how to find the parameters. It also gives no useful width bound here, and says nothing about held-out error.
- **Depth.** Murphy (p. 434) reports experimental and theoretical arguments that deeper networks do better than shallow ones, because later layers reuse earlier features. This is not a theorem for every target; keep it to one sentence.
- **Learned versus fixed features.** A kernel fixes phi before training; here W_1 and b_1 are trained. The `ntk` limit is the exception where training leaves the features unchanged.

## 5. Check yourself

1. Show that with phi(a) = a the XOR mixed difference is 0 for every choice of weights and depth.
2. New setting: with phi(a) = a^2, find one hidden unit and an affine readout that compute XOR. Answer (ours): y = (x_1 - x_2)^2. Then explain why this does not contradict the polynomial exclusion: fitting one function differs from approximating all.
3. Count the parameters of a d → m → k MLP. Answer: (d+1)m + (m+1)k.

## Verification, sources and gaps

- Numbers checked by the figure script's assertions: hidden outputs (0,1,1,0); no-ReLU outputs (2,1,1,0); best affine fit 0.5 everywhere, MSE 0.25.
- Read: Bishop pp. 227-230 and Murphy pp. 426-428, 434 from the added books; Goodfellow et al. 6.1 from the authors' web page (no page numbers cited, since the HTML is a conversion).
- Not opened: Minsky and Papert 1969, Rosenblatt 1958, Cybenko 1989, Hornik et al. 1989 and 1991, Leshno et al. 1993 (usual source of the non-polynomial condition). Cite them only through Bishop or Murphy. Write no "first".
- Disputed history (what *Perceptrons* proved about multilayer nets) was not checked. Leave it out.
- TinyCLIP's activation and widths were not checked here; they belong to `block`/`vit`. Make no TinyCLIP numerical claim on this page.
- Figure licences: Goodfellow et al. figures 6.1-6.2 carry no open licence that we verified; Bishop figure 5.1 is copyrighted; Murphy's book is CC BY-NC-ND, so cropping or adapting its figure 13.1 is not allowed. Use only our figure.

## Appendix: figure script (ours; ran)

```python
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
X=np.array([[0,0],[1,0],[0,1],[1,1]],float); y=np.array([0,1,1,0])
W=np.ones((2,2)); b=np.array([0,-1.]); v=np.array([1,-2.])
H=np.maximum(X@W+b,0); assert (H@v==y).all()
assert ((X@W+b)@v==[2,1,1,0]).all()
D=np.c_[np.ones(4),X]; c=np.linalg.lstsq(D,y,rcond=None)[0]
assert np.allclose(D@c,.5) and np.isclose(((D@c-y)**2).mean(),.25)
plt.rcParams.update({"font.size":15})
fig,ax=plt.subplots(1,2,figsize=(8,4.4),dpi=150)
for a,P,title,l in [(ax[0],X,"Input x",("$x_1$","$x_2$")),(ax[1],H,"Hidden features z",("$z_1$","$z_2$"))]:
    for k,m,col in [(0,"o","#0072B2"),(1,"s","#D55E00")]:
        a.scatter(*P[y==k].T,marker=m,s=160,c=col,label=f"target {k}",zorder=3)
    a.set_title(title); a.set_xlabel(l[0]); a.set_ylabel(l[1]); a.set_aspect("equal")
    a.set_xlim(-.4,2.4); a.set_ylim(-.4,2.4); a.set_xticks([0,1,2]); a.set_yticks([0,1,2])
    a.spines[["top","right"]].set_visible(False)
t=np.array([-.3,2.4]); ax[1].plot(t,(t-.5)/2,"k--",lw=1.5); ax[1].text(.3,1.6,"$z_1-2z_2=1/2$",fontsize=13)
ax[1].text(1.12,-.28,"(1,0), (0,1)",fontsize=12)
h,l=ax[0].get_legend_handles_labels(); fig.legend(h,l,loc="lower center",ncol=2,frameon=False)
fig.tight_layout(rect=(0,.09,1,1)); fig.savefig("public/figures/mlp/xor-features.webp")
```
