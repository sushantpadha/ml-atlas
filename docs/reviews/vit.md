DRAFTED. The survey is ready for owner reading and deep technical review.

Compared the full style diff from `f1bff23d` to `cf965347`. It kept the equations, citations, and section IDs. It added an exact pixel count, a CLIP readout explanation, and section links. The abstract now ties the required value width to the kernel matrix rank. The patch appendix specifies a bias-free projection and clarifies why its right inverse preserves rank. The permutation appendix makes independence of the initial tables from the rest of the model explicit as a sufficient condition.

The source pack supplies the paper references and evidence. Figure 4's five-shot accuracies are approximate readings. The NFNet comparison uses a ViT result from another study and estimated ViT compute. The Li et al. result is cited as a preprint. The six raster figures retain the pack's source credit and accessible descriptions.

## Checks

- The patch projection matches a convolution with patch-sized kernel and stride. The ViT-B/16 and B/32 counts are 86,567,656 and 88,224,232 with a 1,000-class linear head. Under the same conventions L/16 and H/14 count 304,326,632 and 632,045,800. The paper's rounded architecture counts use its own model conventions.
- The block count is the sum of four projections, two attention products and two MLP matrices. The score counts include the class row. From patch side 16 to 8, materialised scores grow by 15.88 times and block multiplications by 4.47 times. The B/16 to B/32 score ratio is 15.52, and the 224 to 384 pixel ratio at patch side 16 is 8.58.
- The class-query softmax assigns about 0.787 to one gull among two sky patches and 0.468 to each of two gulls among one sky patch. The class row is invariant when a row permutation fixes it and moves each patch together with its position vector. The checks also relabel the patch projection to absorb an input-coordinate permutation. The training argument needs an invariant initialisation law, a matching loss and optimiser update under relabelling, and coupled data order and randomness.
- Each target exists on the padded grid. The non-target exponential sum is bounded by the full integer lattice sum minus its origin, which gives the image-size-independent off-target mass bound. Multiplying twice the input bound by that mass and the maximum absolute kernel column sum gives the coordinatewise bound. The Sobel test reproduces maximum errors 2.556, 0.4383 and 0.008380 at score scales 2, 4 and 8.
- The finite-score obstruction uses independent kernel matrices and an unpadded off-window key. It assumes content-independent scores. With one extra head, scaling and subtracting the uniform row recovers each target indicator at a fixed padded size. The numerical check uses a kernel with a nonzero sum so the uniform head has a nonzero contribution. The float32 check separates rounding an exponential to zero from rounding its sum with one to one.
- The patch derivation groups taps into at most nine offset matrices for radius at most one patch side. The check includes equality at that radius and a rectangular grid. For the generic single-output 3x3 kernel at patch side 16, the centre, edge and corner rank caps come from the numbers of output pixels they can affect. A kernel supported only at the centre, the corresponding edge tap, or the corresponding corner tap attains each cap for that offset. This makes a maximal minor nonzero for each offset, so each cap is attained generically. The measured ranks require 12 heads of width 64 for this construction. The absolute-position version tests separate content and position coordinates against relative scores and a direct convolution. These constructions use zero padding, enough output width and head capacity, and one attention layer without a preceding norm or class row.
- The A0 link leads to the existing exercise. The chapter leaves the exercise unsolved.

The source-pack script, `checks/vit.py` and `npm run check` passed. The full check ran on CPU and passed all 180 chapter scripts and samples. Browser coverage belongs to the batch integration.

## Proposed integration entries

In `src/graph.ts`, use this source list for the existing `vit` node. The node's title, tier, part and prerequisites already match the assignment.

```ts
vit: ["vit", "clip", "tiny", "bishop", "nonlocal", "bello19", "ramachandran19", "cordonnier-conv", "convstem", "howtotrainvit", "li-patchconv", "deit", "convit", "swin", "convnext", "convnets-scale"],
```

The table gives the new `src/sources.json` entries from the pack. The proposed `opened` date is 2026-12-29.

| ID | title | authors | year | bestFor | url |
| --- | --- | --- | --- | --- | --- |
| nonlocal | Non-local Neural Networks | Wang et al. | 2018 | Non-local operations for long-range dependence in CNNs | https://arxiv.org/pdf/1711.07971 |
| bello19 | Attention Augmented Convolutional Networks | Bello et al. | 2019 | Concatenating attention and convolutional features | https://arxiv.org/pdf/1904.09925 |
| ramachandran19 | Stand-Alone Self-Attention in Vision Models | Ramachandran et al. | 2019 | Replacing ResNet spatial convolutions with local self-attention | https://arxiv.org/pdf/1906.05909 |
| cordonnier-conv | On the Relationship between Self-Attention and Convolutional Layers | Cordonnier, Loukas and Jaggi | 2020 | Theorem 1 and lemmas 1 and 2 for pixel attention, and section 4 for learned relative-position heads | https://arxiv.org/pdf/1911.03584 |
| convstem | Early Convolutions Help Transformers See Better | Xiao et al. | 2021 | The patch projection as a strided convolution and evidence for convolutional stems | https://arxiv.org/pdf/2106.14881 |
| howtotrainvit | How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers | Steiner et al. | 2022 | Augmentation, regularisation and schedule length across pre-training sets | https://arxiv.org/pdf/2106.10270 |
| li-patchconv | Can Vision Transformers Perform Convolution? | Li, Chen, He and Hsieh | 2021 | Theorem 1 and corollary 4 for relative-position attention on patches | https://arxiv.org/pdf/2111.01353 |
| convit | ConViT: Improving Vision Transformers with Soft Convolutional Inductive Biases | d'Ascoli et al. | 2021 | Convolutional initialisation and the ImageNet data-fraction ablation | https://arxiv.org/pdf/2103.10697 |
| swin | Swin Transformer: Hierarchical Vision Transformer using Shifted Windows | Liu et al. | 2021 | Shifted-window cost and the position-bias and shift ablations | https://arxiv.org/pdf/2103.14030 |
| convnext | A ConvNet for the 2020s | Liu et al. | 2022 | ResNet recipe and architecture changes, and the single-resolution comparison | https://arxiv.org/pdf/2201.03545 |
| convnets-scale | ConvNets Match Vision Transformers at Scale | Smith, Brock, Berrada and De | 2023 | Comparison of NFNet and published ViT transfer at similar estimated compute | https://arxiv.org/pdf/2310.16764 |

In `docs/status.json`, use `"vit": {"status": "drafted", "commit": ":/Finish the Vision Transformer survey"}`. If the final integration changes the commit subject, use its subject here. The `reader` and `resize` anchors still support the existing `src/revision.ts` entry.
