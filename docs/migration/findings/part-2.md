# Part 2 findings

The owner decides on the first two lists.

## Topics the text lacks

None. The topics of the six written chapters come from their headings, and no old plan asked for more.

## Proposed text changes

- `transformer-mlp.mdx:7`: keep the example of two flags, but cut the proof that no affine function computes XOR and link `#/mlp/affine`. `mlp` owns it.
- `initialisation.mdx:152-162`: cut the "Use and cost" column and link `#/activations/choice`, which compares the same activations. Keep the weight variances, which `initialisation` owns.
- `initialisation.mdx:166`: cut the soft threshold of the lasso. `activations` owns it (`activations.mdx:69`).

## Planned chapters to merge or drop

- `bahdanau-attention`: `attention` already has the alignment, the additive score and its cost, and the experiment on sentence length (sections `pronoun`, `use` and `evidence`). Only the equations of the encoder and decoder are left.

## Plans outside this part

- `vit`: its `replaced` edge to `convolution` says too much. `vit.mdx:229-244` still offers convolutional stems and ConvNeXt as choices.

## Open doubts

- `initialisation` and `activations` use backpropagation, but the tour has `backprop` after them, at stop 32 against 18 for `initialisation`. `backprop.mdx:404` also treats initialisation as later. A `needs` from `initialisation` to `backprop` would move `backprop` and the chapters it needs forward. No edge was added.
- `layernorm` is `coveredBy` `batchnorm`, but `layernorm.mdx` already proves the Jacobian of standardisation and the invariances of a weight matrix. The `batchnorm` plan leaves both to `layernorm`. The survey edge may be wrong now.
- `vae` takes its bound from `em`. This is a `needs`, though `coveredBy` could also fit.
- `convolution` leaves translation equivariance to `vit`, because `vit.mdx:134` already proves that a linear equivariant map is a circular convolution. Once `convolution` is written, the owner may prefer the proof there.
- Several planned chapters have no paper in `book/sources.json`, among them `lstm`, `gan`, `diffusion`, `vgg` and `inception`. Their essences and topics are not checked against a source. Research should do that.

## Faults in cleaning.md

- It is written for written chapters. It does not say how to check the essence of a planned chapter, or to read the passages of written chapters that link to it.
- "Finish" asks for four lists. `part-0.md` also has "Planned chapters to merge or drop" and "Faults in cleaning.md", and a part with planned chapters needs both.
