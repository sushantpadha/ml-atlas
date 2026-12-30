# Masked image modelling

Research pack for `masked-image`, Part 4. Scope comes from the Part 4 proposal on [issue 10](https://github.com/sushantpadha/ml-atlas/issues/10#issuecomment-8198137943). Give the student a short optional page on masked autoencoders next to the SimCLR and DINO branch, with 196 patches and 49 visible tokens, the comparison with two crops trained to agree, and frozen evaluation reported apart from fine-tuning. This is a new page and the only page on the subject. Other parts should link to it and not repeat it. Page numbers are PDF pages of the linked files. "Ours" marks a derivation or constructed example, and [masked-image-check.py](masked-image-check.py) recomputes its numbers.

## Graph entry

Insert the row after `moco` in [the graph](../../src/graph.ts).

~~~ts
["masked-image", 4, "short", 0, "representation", ["representation", "vit"], "Masked image modelling", "What can hidden patches teach an encoder without labels?", "Hide most patches, encode the rest, and score a small decoder only on the pixels it could not see."],
"masked-image": ["mae", "simmim", "beit", "contextenc", "dae", "vit", "bert", "simclr", "ibot", "park23-ssl", "zhang22-mask", "dinov2", "bishop", "murphy"],
connect("masked-image", "bert", "BERT predicts selected words in place. MAE restores the missing patch positions in the decoder.");
connect("masked-image", "autoencoders", "Denoising and masked reconstruction both train an encoder to predict clean data given incomplete inputs.");
relate("masked-image", "simclr", "tradesOff", "MAE predicts pixels within one view. SimCLR compares views and needs other examples for its negatives.", "mae");
~~~

Keep nothing dependent on it, so that it stays optional. `vit` and `bert` are earlier in Part 3. The pipeline assumes ViT. The BERT comparison supplies its own corruption rule. `dino` in Part 5 may link back. The link to `autoencoders` is a `connect` and not a need, since the student can follow the page without it.

## Old plan lines

In the anchor table append `masked-image` to the satellites of `representation`, which then reads `triplet`, `metric-learning`, `simclr`, `moco`, `masked-image`, `augmentation`, `dino`. Add as an entry after `moco`:

~~~md
### masked-image

**Essence.** Most patches are removed before the encoder runs. A small decoder must recover their pixels, so it can improve on a position-only predictor when visible content changes the expected target.

**Question.** SimCLR and DINO choose augmentations that should not matter and train views to agree. Can an encoder learn from one view by predicting what was hidden?

**Main result.** With squared error the best prediction is the conditional mean of the hidden pixels given the visible ones. With a mask independent of the image, the best position-only predictor gives the mean at each position. Its excess risk is the mean squared change in the conditional mean when visible pixels are revealed. With 196 patches and 75 per cent masking the encoder sees 49 patches.

**Sections.** Introduction and history. The encoder and decoder. What the loss rewards. Masking ratio. Comparison with two crops. Frozen and fine-tuned results.

**Appendix.** Derive the conditional risk gap, test a dependent target with constant mean and compute the probability of missing every neighbour.

**Neighbours.** `representation` owns the probe and collapse under agreement. `bert` owns the 15 per cent rule and corruption of tokens. `vit` owns patches and positions. `dino` owns the teacher.

**Sources.** `mae`, pp. 1-8 and 11. `simmim`, pp. 3-7. `beit`, pp. 2-8. `contextenc`, pp. 1-4. `dae`, pp. 2-3. `park23-ssl`, pp. 1-9. `zhang22-mask`, pp. 4-9.

**Open points.** When predictable means vary, a sufficiently expressive predictor beats collapse. This gives no guarantee of optimisation success or semantic transfer.
~~~

## Writing order and preservation

Aim for 1,200 to 1,800 words in the body, since the depth is `short`. Suggested section ids: `hide`, `pipeline`, `target`, `ratio`, `agreement`, `evidence`, `questions`, with appendix `collapse`. There is no old text, figure, revision prompt or browser assertion to port. Link to the section `probe` of [representation](../../book/chapters/representation.mdx) and do not define the frozen probe again. The hidden answer in `bert` already says why hiding 80% of a text leaves little context. Link it when discussing the ratio.

Notation. $x$ is the image as a sequence of $N=196$ patches, each a vector of 768 pixel values. $M$ is the set of hidden positions and $V$ the visible ones. $x_M$ and $x_V$ are the two parts. $f$ is the encoder, $g$ the decoder and $\hat x=g(f(x_V),M)$ the prediction. $d$ is a width and $L$ a depth.

**Core statement for the page.**

> **Masked autoencoder.** Remove a random subset $M$ of the patches. Encode only the visible patches with their positions. Insert one shared learned vector at every missing position, add positions, and let a small decoder predict the pixels. The loss is the mean squared error over $M$. After training, discard the decoder.

## 1. Introduction and history

Start from what the student has. In `representation`, a constant encoder makes two views agree perfectly, so agreement needs negatives, a teacher or some other restraint. Augmentations specify which changes the loss asks the model to tolerate. For masked prediction the image supplies a target, without an explicit equality between two views. The choice of crop, target and mask still affects what the model learns.

- **1987, denoising networks.** Vincent et al. say that denoising with autoencoders "was actually introduced much earlier" and cite LeCun (1987) and Gallinari et al. (1987) ([2008, p. 3](https://www.cs.toronto.edu/~larocheh/publications/icml-2008-denoising-autoencoders.pdf#page=3)).
- **2008, denoising autoencoders for features.** [Vincent et al., pp. 2-3](https://www.cs.toronto.edu/~larocheh/publications/icml-2008-denoising-autoencoders.pdf#page=2) set a fixed fraction of the inputs to zero and reconstruct the clean input. The identity map no longer solves the task (pp. 2-3). Their loss covers all components.
- **2016, context encoders.** [Pathak et al., pp. 1-4](https://arxiv.org/pdf/1604.07379#page=1) remove a region of an image and train a convolutional network to fill it. The squared error is measured on the hidden region. They observe that it prefers the mean and gives blurred results, and add an adversarial loss for sharpness.
- **2018, BERT.** [Devlin et al., p. 4](https://arxiv.org/pdf/1810.04805#page=4) select 15% of WordPiece positions for prediction. Of the selected positions, 80% receive a mask token, 10% receive a random token and 10% keep the original. All positions remain in the encoder. Link [BERT, corrupt](../../book/chapters/bert.mdx).
- **2020, ViT.** Dosovitskiy et al. try masked patch prediction. They select 50% of patch embeddings for the 80/10/10 corruption rule and predict a mean colour from 512 possibilities. Pre-training used JFT for one million steps. ViT-B/16 reached 79.9% on ImageNet, 2 points above training from scratch and 4 points below supervised pre-training ([pp. 9 and 14](https://arxiv.org/pdf/2010.11929#page=14)).
- **June 2021, BEiT.** [Bao et al., pp. 2-4](https://arxiv.org/pdf/2106.08254#page=2) predict discrete codes from a separately trained image tokeniser with 8,192 codes, with about 40% of patches hidden in blocks.
- **November 2021, MAE and SimMIM.** [He et al.](https://arxiv.org/pdf/2111.06377) and [Xie et al.](https://arxiv.org/pdf/2111.09886) show at almost the same time that plain pixels are a sufficient target.

He et al. ask why vision lagged behind language and give three reasons ([p. 1-2](https://arxiv.org/pdf/2111.06377#page=1)). ViT made it straightforward to assign patch positions and to remove selected tokens before encoding. Images have much spatial redundancy, so a missing patch can be filled from its neighbours. The decoder predicts pixels, which carry less meaning than words. These are the authors' explanations.

End the introduction with the questions. Where do the missing positions come back? What must the decoder predict? Why hide so much? What does the encoder learn that two agreeing crops do not teach?

## 2. The pipeline with real shapes

[Murphy, PDF pp. 711-712, sec. 20.3.2](https://probml.github.io/pml-book/book1.html) treats denoising with Gaussian or dropout corruption. Carry over the distinction between corrupted input and clean target. The visible-only sequence is specific to the asymmetric MAE design. [ViT, pp. 3-5, Eq. 1 and Table 1](https://arxiv.org/pdf/2010.11929#page=5) supplies the patch map and the 24-block, width-1024, MLP-width-4096 encoder used in the count.

Take a $224\times224$ image and patches of side 16. There are $14\cdot14=196$ patches of $16\cdot16\cdot3=768$ values each.

1. Embed the patches and add positions, which gives $196\times1024$ for ViT-L.
2. Shuffle at random and keep the first 49. The other 147 are removed, not replaced.
3. Run the encoder on 49 patch rows and one auxiliary row, giving 50 rows of width 1024. The auxiliary row becomes the class token for classification.
4. Project to the decoder width 512.
5. Append 147 copies of one learned mask vector and undo the shuffle. The missing positions return here.
6. Add positions again. Without them, all mask tokens would be the same vector and would receive the same prediction.
7. Run an eight-block decoder on 196 patch rows plus the auxiliary row. Ignore the auxiliary output and map each patch output to 768 pixel values.
8. Average the squared error over the 147 hidden patches. Backpropagate through both networks.

[He et al., pp. 3-4, sec. 3](https://arxiv.org/pdf/2111.06377#page=3) describe the shuffle and loss. [Appendix A.1, p. 11](https://arxiv.org/pdf/2111.06377#page=11) specifies the auxiliary row. In the following pseudocode each image gets its own independent permutation. Indexing is on the patch axis. In a batch use a separate gather for each example. Keep the auxiliary row out of the permutation.

~~~text
order = argsort(rand(196))
restore = argsort(order)
patch_rows = project(raw_patches) + enc_pos       # [196, 1024]
visible = patch_rows[order[:49]]
latent = to_decoder(encoder(concat(cls, visible))) # [50, 512]
shuffled = concat(latent[1:], mask.expand(147, 512))
tokens = concat(latent[:1], shuffled[restore]) + dec_pos
pred = to_pixels(decoder(tokens)[1:])             # [196, 768]
loss = ((pred - target) ** 2).mean(-1)[order[49:]].mean()
~~~

**Trace the permutation by hand.** In a two by two grid with row-major ids 0, 1, 2, 3, draw `order = [2,0,3,1]`. Keep only patch 2, with its original position 2 attached. After encoding, the patch portion of the list is `[h2,m,m,m]`. Its inverse permutation is `[1,3,0,2]`. Gathering in that order gives `[m,m,h2,m]`. Applying the forward permutation twice would place the visible vector at 1. This is a useful test because the wrong list has the right shape. Attach decoder position $i$ to the row restored to slot $i$. In a full self-attention decoder with shared token maps, no position-dependent bias and no dropout, exchanging identical mask rows leaves the input unchanged. Equivariance forces the outputs of those rows to be identical. This is why the decoder also needs position information. Link [ViT, permutation](../../book/chapters/vit.mdx).

For a batch let $M_b$ be the hidden ids for image $b$, $t_{bi}$ its target vector and $\hat x_{bi}$ its prediction. For fixed-size masks with $|M_b|=147$, the paper's mean squared error is

$$
\mathcal L=\frac{1}{B\cdot147\cdot768}
\sum_{b=1}^B\sum_{i\in M_b}\|\hat x_{bi}-t_{bi}\|_2^2.
$$

There are 112,896 scored scalars per image. For a hidden row the derivative with respect to its output is $2(\hat x_{bi}-t_{bi})/(B\cdot147\cdot768)$. A visible prediction has derivative zero. Visible *states* receive gradients through their contributions to the hidden rows by attention. Take one toy image, one scalar per patch, and residuals `[1,-2,100,2]` in grid order. The mask excludes 2. The loss is $(1+4+4)/3=3$ regardless of the error 100 at the visible output. Scoring all four would give 2502.25. At zero masking the masked mean is undefined. At full masking no image content reaches the encoder.

Use raw targets for the main trace. The alternative in [He et al., p. 4](https://arxiv.org/pdf/2111.06377#page=4) subtracts each patch's own mean and divides by its own standard deviation across all pixel values in that patch. For an implementation specify a small positive stabiliser for constant patches, for example divide by $\sqrt{v+\epsilon}$ where $v$ is the mean squared deviation. This is a numerical convention for the example. Keep hidden statistics on the target side. Passing the hidden mean to the decoder would leak information about the answer. The theorem below applies to whichever target was chosen. In general the conditional mean of a normalised patch differs from the normalisation of its conditional mean.

**Why a visible row receives a gradient.** In a scalar decoder let the prediction for a hidden position be $\hat t=a h$ where $h$ comes from a visible patch. At $h=2,a=3,t=4$ the loss is 4. Its derivative with respect to $h$ is $2a(ah-t)=12$. This one edge suffices to refute the claim that masking the output loss freezes the visible encoder. The real graph has many such paths and sums their derivatives.

**Why the encoder sees no mask tokens.** At test time the encoder receives a full image, and an encoder trained on inputs that are mostly mask tokens meets a different kind of input. Putting mask tokens into the encoder lowered the linear probe from 73.5 to 59.6 and fine-tuning from 84.9 to 84.2 (p. 5, Table 1c). It also costs 3.3 times as many operations.

**Cost (ours).** Use the count for a transformer block of $12Nd^2$ multiply-accumulates for the matrices plus $2N^2d$ for attention. ViT-L with $d=1024$ and 24 blocks takes 61.4 G on 197 tokens and 15.2 G on 50 tokens. The ratio is 4.03 and not 16, because the pairwise term is a small part at this length. The decoder with $d=512$ and 8 blocks takes 5.3 G on all 197. The encoder with mask tokens and the decoder would cost $66.7/20.5=3.25$ times as much, which agrees with the paper's 3.3. These counts cover the block matrices. They omit patch embedding, the two changes of width, softmax, normalisation and data movement. At fixed batch the encoder does fewer operations even though projection of all 196 input patches may occur before the shuffle.

[He et al., p. 5, Table 2](https://arxiv.org/pdf/2111.06377#page=5) timed 800 epochs in TensorFlow on 128 TPU-v3 cores. With the same eight-block decoder, ViT-L took 42.4 hours with mask tokens in the encoder and 15.4 hours without, a reported 2.8 times speedup. Reducing the decoder to one block gave 11.6 hours and 3.7 times versus the original. Their 4.1 times comparison uses ViT-H, a one-block decoder and an estimated 119.6-hour baseline extrapolated from ten epochs. For a clean comparison keep the first pair. Recognition after pre-training uses all patches and drops the decoder, so the encoder's training saving gives no such inference guarantee.

The attention pair count alone falls by $(196/49)^2=16$. Point out that a learner who quotes only this number overstates the saving.

## 3. What the loss rewards

**Best prediction.** In the following proof write $\hat x$ for the hidden rows alone. Use the square-loss decomposition in [Bishop, PDF pp. 67-68, sec. 1.5.5](https://www.microsoft.com/en-us/research/uploads/prod/2006/01/Bishop-Pattern-Recognition-and-Machine-Learning-2006.pdf#page=67) component by component. Order the hidden rows by spatial index so their concatenation always has the same length. Among all functions of $(x_V,M)$, the squared error $\mathbb E\|x_M-\hat x\|^2$ is minimised by $\hat x=\mathbb E[x_M\mid x_V,M]$, provided second moments are finite.

*Proof.* Write $m=\mathbb E[x_M\mid x_V,M]$. Then $\mathbb E\|x_M-\hat x\|^2=\mathbb E\|x_M-m\|^2+\mathbb E\|m-\hat x\|^2$, since the cross term has conditional mean zero. The first term does not depend on $\hat x$. $\square$

For the unnormalised vector loss the minimum risk is the expected trace of the conditional covariance. Divide by the number of scored scalars for the mean in section 2. If a hidden pixel is $+1$ or $-1$ with equal chance given what is visible, the best prediction is 0 with error 1. A sharp guess of $+1$ has error 2. Reconstructions are therefore blurred where the image is uncertain. A blurred output is what this loss asks for, and does not show that training failed.

**Where the information comes from (ours).** Let one visible bit and one hidden bit be $\pm1$ with equal chance, and equal with probability $q$. The best prediction is $(2q-1)$ times the visible bit, and the least error is $1-(2q-1)^2$.

| Agreement $q$ | Best prediction from a visible $+1$ | Least error |
| ---: | ---: | ---: |
| 0.5 | 0 | 1 |
| 0.75 | 0.5 | 0.75 |
| 0.9 | 0.8 | 0.36 |
| 1 | 1 | 0 |

**Appendix. When does a constant encoder lose?** Write $Y$ for the concatenated hidden targets and $H=f(x_V,V)$ for everything the encoder passes on. Assume a fixed number of hidden positions, a mask independent of the image, finite second moments and no other path from the pixels to the decoder. Allow all square-integrable decoders. A decoder given positions alone can predict $m_0=\mathbb E[Y\mid M]$. At position $i$ this is the population mean target for that position, which can vary across the sky and ground in a collection of photographs. With encoded content the optimum becomes $m_H=\mathbb E[Y\mid H,M]$. Apply the same expansion with $\hat x=m_0$. The improvement in unnormalised risk is exactly

$$
R(M)-R(H,M)=\mathbb E\|m_H-m_0\|^2.
$$

Here $R$ is the minimum risk given the arguments. An encoder constant across images at each mask can attain the lower of these two risks only if the conditional means agree almost surely. Full visible content strictly helps precisely when it changes a conditional mean with positive probability. To turn this into a claim about a network class, that class must contain a predictor that can exploit the change. No claim about reaching such parameters by gradient descent follows. If the mask depends on content, even the pattern of missing patches can convey information.

**Counterexample.** Reveal a fair bit $U$ and hide $Y=(1+U)S$ where $U$ is 0 or 1 and $S$ is an independent fair sign. The visible bit tells the magnitude of the hidden scalar exactly. Both conditional means are zero. Predicting zero gives $(1+4)/2=2.5$ with or without $U$. Dependence alone does not suffice. In the earlier sign example, by contrast, $q=0.9$ reduces risk by $0.8^2=0.64$. Compare with the plain squared distance between two representations in [Representation learning](../../book/chapters/representation.mdx). A constant output always makes that distance zero. That observation applies to the distance alone. SimCLR also includes a denominator of other candidates.

Even when a constant loses, one predictable nuisance can suffice. A watermark repeated across all patches is predictable from any one of them, so the loss rewards encoding it. Zhang et al. prove a related bound and find that MAE features can still occupy few dimensions. Adding a term that spreads the features raised the ImageNet linear probe from 55.4 to 58.5 for ViT-B and from 62.2 to 65.8 for ViT-L, while fine-tuning changed from 82.9 to 83.0 and from 83.3 to 83.2 respectively ([p. 9, Table 1](https://arxiv.org/pdf/2210.08344#page=9)).

**Why measure only the hidden patches.** The visible patches are inputs. Copying them needs no understanding of the rest. With error 0.8 on hidden patches and 0 on visible ones, the mean over all patches is 0.6 and hides part of the quantity of interest. Including them lowered accuracy by about 0.5% in MAE (p. 4) and from 82.8 to 81.7 in SimMIM (p. 6, Table 4).

## 4. Why three quarters are hidden

BERT selects 15% of positions for prediction. Use that fraction as a comparison with a uniform image mask of fixed size. Condition on a particular interior patch being hidden. The remaining $m-1$ hidden ids are a uniform subset of 195 positions. For any specified $j$ neighbours, the probability that all are hidden is $\binom{m-1}{j}/\binom{195}{j}$, since every $j$-subset is equally likely to be among those $m-1$. Equivalently multiply $(m-1-i)/(195-i)$ over $i=0,\ldots,j-1$. Use zero when fewer than $j$ other patches are hidden. The counts below round $196$ times the indicated ratio to the nearest integer.

| Ratio | Hidden | All 4 neighbours hidden | All 8 surrounding hidden |
| ---: | ---: | ---: | ---: |
| 15% | 29 | 0.0004 | 0.0000 |
| 40% | 78 | 0.023 | 0.0005 |
| 60% | 118 | 0.127 | 0.015 |
| 75% | 147 | 0.311 | 0.094 |
| 90% | 176 | 0.646 | 0.414 |

At 15% almost every hidden interior patch touches a visible one, so a local interpolation rule has data to use. At 75% nearly a third of hidden interior patches have no visible patch on any side. For a whole-grid average use 144 interior sites with four side neighbours, 48 edge sites with three and four corners with two. Weight the three probabilities by these counts divided by 196. The result at 75% is about 0.34. At 90% only 20 patches remain and may miss the object. This calculation makes the authors' redundancy argument concrete. It does not predict the best ratio.

**Measured effect for ViT-L** ([p. 4, Figure 5](https://arxiv.org/pdf/2111.06377#page=4)):

| Ratio | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 75% | 80% | 90% |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Fine-tuned | 83.2 | 83.4 | 83.4 | 84.7 | 84.9 | 85.0 | 84.9 | 84.9 | 84.5 | 83.0 |
| Linear probe | 54.6 | 58.9 | 61.7 | 67.0 | 69.9 | 71.8 | 73.2 | 73.5 | 71.8 | 66.1 |

The probe rises by 19 points up to 75%. Fine-tuning is nearly flat from 40% to 80%. The two measures would lead to different conclusions about how sensitive the method is.

**The pattern matters too.** Random masking at 75% gave 84.9 and 73.5. Hiding large blocks at 75% gave 82.8 and 63.9, and a regular grid gave 84.0 and 66.0 (p. 5, Table 1f). [He et al., p. 6, Fig. 6 and mask sampling discussion](https://arxiv.org/pdf/2111.06377#page=6) report lower training loss and sharper reconstruction on the regular grid. Keeping one corner per two by two cell can still leave a hidden patch with only a diagonal visible neighbour.

**The best ratio depends on the method.** SimMIM keeps mask tokens in the encoder and uses a linear head. With mask squares of side 32, accuracy was good from 10% to 70% and best at 50% in its sweep ([p. 5, Table 1](https://arxiv.org/pdf/2111.09886#page=5)). Do not write that images need 75% masking in general.

## 5. Compared with two agreeing crops

| | Two views (SimCLR, DINO) | Hidden patches (MAE) |
| --- | --- | --- |
| Input per step | two or more augmented crops | one crop, a quarter of its patches |
| Target | another view's representation | pixels of the same image |
| Constant encoder | solves plain agreement alone | loses if a better conditional mean is attainable |
| Desired invariance | defined by the view pair | no explicit equality across views |
| Colour jitter | helps SimCLR in its crop experiments | lowers both scores in Table 1e |
| Thrown away after training | projection head, or teacher | decoder |

**One loss per view or one loss per pixel.** [Chen et al., pp. 2-3, Eq. 1 and Algorithm 1](https://arxiv.org/pdf/2002.05709#page=3) make two crops for each of $B$ images. The projected feature for a crop chooses its sibling among $2B-1$ candidates after excluding itself. With $B=2$ and identical normalised features the sibling gets probability $1/3$ and the loss per anchor is $\log 3$. With $B=1$ it gets probability one whatever the representation. MAE's per-image mask still supplies 112,896 supervised scalars in a batch of one. They need not be independent. These counts explain different uses of the batch without comparing the numerical scales of the losses.

**Augmentation.** MAE with no augmentation except a centre crop still reached 84.0 fine-tuned and 65.7 linear. Random resized crops gave 84.9 and 73.5, and adding colour jitter lowered both to 84.3 and 71.9 (p. 5, Table 1e). With cropping as the only augmentation, BYOL loses 13 points and SimCLR 28 on the linear probe, as He et al. quote (p. 6). The random mask changes at every step and makes new training examples by itself.

**Same image, different incentive (ours).** Return to the colour and shape example in `representation`. If the two views have different colours and the same shape, agreement rewards dropping colour. A masked model must predict the colour of the hidden half, and the visible half tells it. Reconstruction rewards keeping colour. Whether that is an advantage depends on the later task. A downstream classifier may then have to learn to ignore colour.

**What the networks learn.** Park et al. compare the contrastive method MoCo v3 with SimMIM on ViT-B. The contrastive model attends more globally, relies on low spatial frequencies and gains most in its later layers. The masked model attends more locally, uses high frequencies and gains in early layers ([pp. 1-9](https://arxiv.org/pdf/2305.00729#page=1)). A weighted sum of the two losses did better than either (p. 9, Figure 12). This is a study of selected models and not a law about both families.

**Methods that combine them.** iBOT adds masked patches to DINO's self-distillation, so the target for a hidden patch is a teacher's output and not a pixel ([p. 4](https://arxiv.org/pdf/2111.07832#page=4)). [DINOv2, pp. 5-6](https://arxiv.org/pdf/2304.07193#page=5) combines image-level and patch-level losses. This adds a teacher forward pass and distribution targets. Link `dino` for the teacher update.

## 6. Frozen and fine-tuned results

Keep the two columns apart. The *linear probe* freezes the encoder and trains one linear layer, as in `representation`. It asks whether classes are linearly separable already. *Fine-tuning* updates all weights with labels. It asks how good a starting point the encoder is. MAE's probe inserts a batch normalisation without learned scale before the linear layer (p. 11). State this when comparing probes.

[He et al., p. 7, Fig. 9](https://arxiv.org/pdf/2111.06377#page=7) compare zero, one and all 24 tuned blocks on the same 800-epoch baseline. Linear probing gave 73.5, tuning one block gave 81.0 and full tuning gave 84.9. Tuning only the final MLP sub-block gave 79.1. Use those three main values together on the short page before showing results from other recipes.

**ImageNet, fine-tuned** (p. 7, Table 3):

| Pre-training | ViT-B | ViT-L | ViT-H |
| --- | ---: | ---: | ---: |
| None, He et al.'s recipe | 82.3 | 82.6 | 83.1 |
| DINO | 82.8 | | |
| MoCo v3 | 83.2 | 84.1 | |
| BEiT | 83.2 | 85.2 | |
| MAE | 83.6 | 85.9 | 86.9 |

[He et al., p. 7, Table 3](https://arxiv.org/pdf/2111.06377#page=7) use ImageNet-1K images at 224 for these columns, with external data for BEiT's tokeniser. The MAE row uses normalised pixels and 1,600 epochs. Keep it separate from the 800-epoch unnormalised baseline in Figure 9. ViT-L from scratch with the original recipe gives 76.5, and 82.5 with the authors' stronger one (p. 4), so quote gains against the strong baseline. Much of what looks like a gain from pre-training can come from the recipe.

**ImageNet, linear probe.** The order changes.

| Encoder | MAE or masked | Two views |
| --- | --- | --- |
| ViT-B, 224 | SimMIM 56.7 | MoCo v3 76.7, DINO 78.2 |
| ViT-L, 224 | MAE 75.1 after 1,600 epochs | MoCo v3 77.6 |

[SimMIM, p. 7, Table 6](https://arxiv.org/pdf/2111.09886#page=7) supplies the ViT-B row. For ViT-L use [MAE, pp. 6-7, Figs. 7 and 9](https://arxiv.org/pdf/2111.06377#page=6). With one more block trained, MAE's ViT-L rises from 73.5 to 81.0, and with four blocks it leads MoCo v3 by 2.6 points (p. 7, Figure 9). Updating a block with labels can also teach new features. The improvement alone cannot show that the frozen encoder already contained all the missing class information. [Appendix A.1, p. 11](https://arxiv.org/pdf/2111.06377#page=11) reports choosing among 50, 100 and 200 epochs for each partial fine-tune.

**Without any fine-tuning, later work widened the gap.** DINOv2's authors measured frozen MAE ViT-H/14 at 76.6 by linear probe and 49.4 by nearest neighbours, against 86.5 linear for their own ViT-g/14 ([p. 12, Table 4](https://arxiv.org/pdf/2304.07193#page=12)). The models differ in size and training data, so this is no controlled comparison of objectives.

**Transfer.** [He et al., p. 8, Tables 4 and 5](https://arxiv.org/pdf/2111.06377#page=8) compare downstream tasks. On COCO detection with ViT-L, box AP was 49.3 with supervised pre-training, 49.3 with MoCo v3, 53.3 with BEiT and 53.3 with MAE (p. 8, Table 4). On ADE20K segmentation, mean IoU was 49.9, 49.1, 53.3 and 53.6 in the same order (p. 8, Table 5). Both masked methods lead here, whichever target they predict. These also train the encoder on the new task.

**Choices inside MAE** (ViT-L, 800 epochs, p. 5, Table 1):

| Choice | Fine-tuned | Linear |
| --- | ---: | ---: |
| Decoder of 1 block | 84.8 | 65.5 |
| Decoder of 8 blocks | 84.9 | 73.5 |
| Pixels | 84.9 | 73.5 |
| Pixels normalised per patch | 85.4 | 73.9 |
| Discrete tokens as in BEiT | 85.3 | 71.6 |

A deeper decoder takes over work that is specific to pixels, so the encoder's last layer can stay more abstract. That is the authors' account. The tokeniser is not needed here. In BEiT's own ablation, however, replacing tokens by pixels lowered ViT-B from 82.86 to 81.04 (p. 8, Table 4). MAE and BEiT differ in masking, decoder and the place of mask tokens, so a target cannot be judged apart from the rest of the design.

**Better pictures are not better features.** SimMIM replaced its linear head by an inverse Swin-T or Swin-B. Fine-tuning accuracy went from 82.8 to 82.4 and 82.5. The inverse Swin-B head reduced reconstruction loss from 0.3743 to 0.3722 at 2.3 times the relative training cost ([Xie et al., pp. 5-6, Table 2 and discussion](https://arxiv.org/pdf/2111.09886#page=5)). A two-layer head made no difference. Do not select an encoder by looking at its reconstructions.

**Keep these two alternatives in the appendix.** [SimMIM, pp. 3-5, Eq. 1 and Table 1](https://arxiv.org/pdf/2111.09886#page=4) masks regions but retains the spatial grid. The default ablation uses Swin-B, 192 by 192 images, 32 by 32 masking units, ratio 0.6, a linear prediction head and mean absolute error over hidden pixel components. A masking unit can cover multiple encoder patches. Absolute error elicits a conditional median per component. At a proposed scalar prediction $a$, the left and right slopes of the expected absolute error are $2P(Y<a)-1$ and $2P(Y\le a)-1$. Zero lies between them precisely at a median. This follows by checking the slopes of each absolute-value term, whose magnitude never exceeds one. For a fair sign, every value in $[-1,1]$ minimises absolute loss, while zero alone minimises squared loss. See [Bishop, PDF p. 68](https://www.microsoft.com/en-us/research/uploads/prod/2006/01/Bishop-Pattern-Recognition-and-Machine-Learning-2006.pdf#page=68).

[BEiT, pp. 3-4](https://arxiv.org/pdf/2106.08254#page=3) retains mask rows and classifies a token id at each hidden patch. For a fixed set of 147 predictions, a head with 8,192 logits would emit 1,204,224 scalars against MAE's 112,896 target coordinates. This is a matched-count illustration. BEiT itself masks about 40%. A discrete target requires a tokeniser or stored codes. [He et al., p. 6](https://arxiv.org/pdf/2111.06377#page=6) estimate the dVAE encoder at 40% of ViT-L FLOPs. Use these distinctions to ask whether the desired constraint is grid compatibility, target choice or encoder work. Changing them together makes a poor test of any one explanation.

**When to use which (synthesis).**

- Use masked pre-training when there will be labels for fine-tuning, when the later task is dense, or when the right invariances are unknown. The last case is an argument from the mechanism, and no experiment on it was read.
- Use a two-view method when features stay frozen and are compared by nearest neighbour or a linear layer.
- With a small labelled set and a good public encoder, start from that encoder.
- Reconsider the ratio and patch size for other data. Redundancy suggests candidates. Measure downstream performance to choose among them.

**Budget.** The paper's default is 800 epochs, and the probe still rose from 73.5 to 75.1 by 1,600 (p. 6, Figure 7). Each epoch shows the encoder only 25% of the patches. A two-crop method shows it 200% or more ([He et al., p. 6](https://arxiv.org/pdf/2111.06377#page=6)). On 128 TPU-v3 cores the authors report 31 hours for 1,600 ViT-L MAE epochs and 36 hours for 300 MoCo v3 epochs ([p. 7](https://arxiv.org/pdf/2111.06377#page=7)). Epoch counts are therefore not a fair measure of cost between the families.

## 7. Limits of the explanation

- The conditional-mean theorem says what the optimal decoder outputs. It does not say which features the encoder must use to get there.
- [Zhang et al., pp. 3-5, Assumption 3.1 and Theorem 3.4](https://arxiv.org/pdf/2210.08344#page=3) relate reconstruction to an alignment bound under an assumption on the existence of an approximate inverse for the decoder. Corollary 3.5 also assumes a bi-Lipschitz decoder. The bound does not derive object categories from a pixel loss. Present it as a partial account.
- Random masking keeps isolated visible patches throughout the image. Results for blocks are worse at the same ratio, so "75%" without the pattern is incomplete.
- The mask sweep is for ImageNet-1K and ViT-L/16. It gives no optimum for a different patch size or image distribution.

## 8. Check yourself

1. **Where do the 147 missing positions return?** After the encoder and before the decoder, as copies of one learned vector plus their positions.
2. **What goes wrong if the decoder gets mask tokens without positions?** They are identical, so every hidden patch gets the same prediction. The best such prediction is the mean of the hidden patches given the visible ones.
3. **Why is a grey, blurred patch sometimes the optimal answer?** Squared error is least at the conditional mean of the possible patches.
4. **Does a constant encoder minimise the loss?** It can if the visible patches leave the conditional mean unchanged. If the mean changes and the network can predict it, a constant loses.
5. **Encoder A has a better linear probe and B is better after fine-tuning. Which is better?** It depends on the use. A suits frozen features, and B suits a task with labels and compute for training.
6. **New setting. Spectrogram patches are nearly constant along time. How would you mask?** Random patches could be filled from neighbours in time. Try a higher ratio or hide whole stretches of time, and choose by the downstream task. This is a prediction from redundancy and needs a test.

## 9. Figures

All are in `public/figures/masked-image/`, under 300 KB and checked at 390 px.

| File | Caption to use | Source |
| --- | --- | --- |
| `mae-architecture.webp` | The encoder receives only visible patches. Mask tokens enter before the decoder, which predicts pixels. | [He et al., Figure 1, p. 1](https://arxiv.org/pdf/2111.06377#page=1) |
| `mae-reconstruction.webp` | Masked input, reconstruction and original for validation images, here with 80% masked, so 39 of 196 patches are visible. The visible patches in the reconstruction are also network output and look worse because they carry no loss. | [He et al., Figure 2, p. 2](https://arxiv.org/pdf/2111.06377#page=2), cropped |
| `mae-mask-ratio.webp` | ViT-L accuracy against masking ratio, fine-tuned above and linear probe below. The two vertical axes have different ranges. | [He et al., Figure 5, p. 4](https://arxiv.org/pdf/2111.06377#page=4) |
| `mae-vs-supervised.webp` | Fine-tuned ImageNet accuracy by model size. The vertical axis starts at 76, which enlarges the differences. | [He et al., Figure 8, p. 7](https://arxiv.org/pdf/2111.06377#page=7) |
| `simmim-masking-variants.webp` | Mask shapes compared by SimMIM at ratio 0.6. | [Xie et al., Figure 2, p. 4](https://arxiv.org/pdf/2111.09886#page=4), rearranged, one variant omitted |

For a short page use the first three. Draw one ourselves: a 14 by 14 grid with a masking slider that shows the visible count and the share of hidden patches without a visible neighbour, with the table in section 4 as its static form. The slider is optional.

## 10. New source keys

`bert`, `vit`, `simclr` and `dino` exist. Register the others in `book/sources.json` with an `opened` date.

| Key | Title, authors, year | URL |
| --- | --- | --- |
| `mae` | Masked Autoencoders Are Scalable Vision Learners, He et al., 2021 | https://arxiv.org/pdf/2111.06377 |
| `simmim` | SimMIM: A Simple Framework for Masked Image Modeling, Xie et al., 2021 | https://arxiv.org/pdf/2111.09886 |
| `beit` | BEiT: BERT Pre-Training of Image Transformers, Bao et al., 2021 | https://arxiv.org/pdf/2106.08254 |
| `contextenc` | Context Encoders: Feature Learning by Inpainting, Pathak et al., 2016 | https://arxiv.org/pdf/1604.07379 |
| `dae` | Extracting and Composing Robust Features with Denoising Autoencoders, Vincent et al., 2008 | https://www.cs.toronto.edu/~larocheh/publications/icml-2008-denoising-autoencoders.pdf |
| `park23-ssl` | What Do Self-Supervised Vision Transformers Learn?, Park et al., 2023 | https://arxiv.org/pdf/2305.00729 |
| `zhang22-mask` | How Mask Matters: Towards Theoretical Understandings of Masked Autoencoders, Zhang et al., 2022 | https://arxiv.org/pdf/2210.08344 |
| `dinov2` | DINOv2: Learning Robust Visual Features without Supervision, Oquab et al., 2023 | https://arxiv.org/pdf/2304.07193 |
| `ibot` | iBOT: Image BERT Pre-Training with Online Tokenizer, Zhou et al., 2021 | https://arxiv.org/pdf/2111.07832 |

## 11. Not opened or not verified

- iGPT (Chen et al., 2020), LeCun (1987) and Gallinari et al. (1987) were not opened. Credit for 1987 is through Vincent et al.
- BYOL and SimCLR's losses under cropping only are quoted through He et al., p. 6, and were not traced to the original tables.
- No model was trained. The neighbour table, operation count and bit example are calculations by this pack.
- The step from "a constant encoder is not optimal" to good features is not proved by any source read here.
- The colour comparison in section 5 and the advice for spectrograms and unknown invariances are reasoning, without an experiment.
- Bishop and Murphy cover prediction losses and denoising. The architecture, mask sweep and transfer results come from the papers.
