# Masked image modelling

Research pack for `masked-image`, Part 4. Scope comes from the Part 4 proposal on [issue 10](https://github.com/sushantpadha/ml-atlas/issues/10): a short optional page on masked autoencoders next to the SimCLR and DINO branch, with 196 patches and 49 visible tokens, the comparison with two crops trained to agree, and frozen evaluation reported apart from fine-tuning. This is a new page and the only page on the subject. Other parts should link to it and not repeat it. Page numbers are PDF pages of the linked files. "Ours" marks a derivation or constructed example, and [masked-image-check.py](masked-image-check.py) recomputes its numbers.

## Graph entry

Insert the row after `moco` in [the graph](../../src/graph.ts).

~~~ts
["masked-image", 4, "short", 0, "representation", ["representation", "vit", "bert"], "Masked image modelling", "What can hidden patches teach an encoder without labels?", "Hide most patches, encode the rest, and score a small decoder only on the pixels it could not see."],
"masked-image": ["mae", "simmim", "beit", "contextenc", "dae", "vit", "park23-ssl", "zhang22-mask", "dinov2"],
connect("masked-image", "bert", "Both hide part of the input and score the prediction of the hidden part. Images need a much higher masking ratio.");
connect("masked-image", "autoencoders", "Reconstruction becomes useful for features when the target is absent from the input.");
relate("masked-image", "simclr", "tradesOff", "Reconstruction needs no negatives or colour augmentation, but its frozen features are less linearly separable by class.", "mae");
~~~

Keep nothing dependent on it, so that it stays optional. `vit` and `bert` are earlier in Part 3. `dino` in Part 5 may link back. The link to `autoencoders` is a `connect` and not a need, since the student can follow the page without it.

## SPINE lines

In the anchor table append `masked-image` to the satellites of `representation`, which then reads `triplet`, `metric-learning`, `simclr`, `moco`, `masked-image`, `augmentation`, `dino`. Add as an entry after `moco`:

~~~md
### masked-image

**Essence.** Most patches are removed before the encoder runs. A small decoder must recover their pixels, so the loss can fall below the variance of the pixels only through dependence between visible and hidden regions.

**Question.** SimCLR and DINO choose augmentations that should not matter and train views to agree. Can an encoder learn from one view by predicting what was hidden?

**Main result.** With squared error the best prediction is the conditional mean of the hidden pixels given the visible ones. A constant encoder can reach only the mean at each position, so its loss equals the pixel variance. With 196 patches and 75 per cent masking the encoder sees 49 patches.

**Sections.** Introduction and history. The encoder and decoder. What the loss rewards. Masking ratio. Comparison with two crops. Frozen and fine-tuned results.

**Neighbours.** `representation` owns the probe and collapse under agreement. `bert` owns the 15 per cent rule and corruption of tokens. `vit` owns patches and positions. `dino` owns the teacher.

**Sources.** `mae`, pp. 1-8 and 11. `simmim`, pp. 3-7. `beit`, pp. 2-8. `contextenc`, pp. 1-4. `dae`, pp. 2-3. `park23-ssl`, pp. 1-9. `zhang22-mask`, pp. 4-9.

**Open points.** Theory explains why full collapse is not optimal, but not why reconstruction yields features that name objects.
~~~

## Writing order and preservation

Aim for 1,200 to 1,800 words in the body, since the depth is `short`. Suggested section ids: `hide`, `pipeline`, `target`, `ratio`, `agreement`, `evidence`, `questions`, with appendix `collapse`. There is no old text, figure, revision prompt or browser assertion to port. Link to the section `probe` of [representation](../../src/chapters/representation.mdx) and do not define the frozen probe again. The hidden answer in `bert` already says why hiding 80% of a text leaves little context. Link it when discussing the ratio.

Notation. $x$ is the image as a sequence of $N=196$ patches, each a vector of 768 pixel values. $M$ is the set of hidden positions and $V$ the visible ones. $x_M$ and $x_V$ are the two parts. $f$ is the encoder, $g$ the decoder and $\hat x=g(f(x_V),M)$ the prediction. $d$ is a width and $L$ a depth.

**Core statement for the page.**

> **Masked autoencoder.** Remove a random subset $M$ of the patches. Encode only the visible patches with their positions. Insert one shared learned vector at every missing position, add positions, and let a small decoder predict the pixels. The loss is the mean squared error over $M$. After training, discard the decoder.

## 1. Introduction and history

Start from what the student has. In `representation`, a constant encoder makes two views agree perfectly, so agreement needs negatives, a teacher or some other restraint. The choice of augmentation also decides what the features ignore. Hidden patches give a different task, in which the image supplies its own target and no invariance is chosen beyond cropping.

- **1987, denoising networks.** Vincent et al. say that denoising with autoencoders "was actually introduced much earlier" and cite LeCun (1987) and Gallinari et al. (1987) ([2008, p. 3](https://www.cs.toronto.edu/~larocheh/publications/icml-2008-denoising-autoencoders.pdf#page=3)).
- **2008, denoising autoencoders for features.** Vincent et al. set a fixed fraction of the inputs to zero and reconstruct the clean input. The identity map no longer solves the task (pp. 2-3). Their loss covers all components.
- **2016, context encoders.** [Pathak et al., pp. 1-4](https://arxiv.org/pdf/1604.07379#page=1) remove a region of an image and train a convolutional network to fill it. The squared error is measured on the hidden region. They observe that it prefers the mean and gives blurred results, and add an adversarial loss for sharpness.
- **2018, BERT.** Masked prediction becomes a standard way to pre-train a text encoder. See [the chapter](../../src/chapters/bert.mdx).
- **2020, ViT.** Dosovitskiy et al. try masked patch prediction. They corrupt 50% of the patches and predict a coarse mean colour. ViT-B/16 reached 79.9% on ImageNet, 2 points above training from scratch and 4 points below supervised pre-training ([pp. 8 and 14](https://arxiv.org/pdf/2010.11929#page=14)).
- **June 2021, BEiT.** [Bao et al., pp. 2-4](https://arxiv.org/pdf/2106.08254#page=2) predict discrete codes from a separately trained image tokeniser with 8,192 codes, with about 40% of patches hidden in blocks.
- **November 2021, MAE and SimMIM.** [He et al.](https://arxiv.org/pdf/2111.06377) and [Xie et al.](https://arxiv.org/pdf/2111.09886) show at almost the same time that plain pixels are a sufficient target.

He et al. ask why vision lagged behind language and give three reasons ([p. 1-2](https://arxiv.org/pdf/2111.06377#page=1)). Convolutional networks had no natural place for mask tokens or positions, which ViT removed. Images have much spatial redundancy, so a missing patch can be filled from its neighbours. The decoder predicts pixels, which carry less meaning than words. These are the authors' explanations.

End the introduction with the questions. Where do the missing positions come back? What must the decoder predict? Why hide so much? What does the encoder learn that two agreeing crops do not teach?

## 2. The pipeline with real shapes

Take a $224\times224$ image and patches of side 16. There are $14\cdot14=196$ patches of $16\cdot16\cdot3=768$ values each.

1. Embed the patches and add positions, which gives $196\times1024$ for ViT-L.
2. Shuffle at random and keep the first 49. The other 147 are removed, not replaced.
3. Run the encoder on $49\times1024$. A class token makes it 50 in practice.
4. Project to the decoder width 512.
5. Append 147 copies of one learned mask vector and undo the shuffle. The missing positions return here.
6. Add positions again. Without them, all mask tokens would be the same vector and would receive the same prediction.
7. Run a decoder of 8 blocks on 196 tokens and map each output to 768 pixel values.
8. Average the squared error over the 147 hidden patches. Backpropagate through both networks.

Source: [pp. 3-4](https://arxiv.org/pdf/2111.06377#page=3) for each step. Pixels may be normalised within each patch, which helped (section 6).

~~~python
order   = argsort(rand(N))                # [196]
restore = argsort(order)
visible = (patches + pos)[order[:49]]     # [49, 1024]
latent  = to_decoder(encoder(visible))    # [49, 512]
tokens  = concat(latent, mask.expand(147, 512))[restore] + dec_pos   # [196, 512]
pred    = to_pixels(decoder(tokens))      # [196, 768]
loss    = ((pred - target) ** 2).mean(-1)[order[49:]].mean()
~~~

**Why the encoder sees no mask tokens.** At test time the encoder receives a full image, and an encoder trained on inputs that are mostly mask tokens meets a different kind of input. Putting mask tokens into the encoder lowered the linear probe from 73.5 to 59.6 and fine-tuning from 84.9 to 84.2 (p. 5, Table 1c). It also costs 3.3 times as many operations.

**Cost (ours).** Use the count for a transformer block of $12Nd^2$ multiply-accumulates for the matrices plus $2N^2d$ for attention. ViT-L with $d=1024$ and 24 blocks takes 61.4 G on 197 tokens and 15.2 G on 50 tokens. The ratio is 4.03 and not 16, because the pairwise term is a small part at this length. The decoder with $d=512$ and 8 blocks takes 5.3 G on all 197. The encoder with mask tokens and the decoder would cost $66.7/20.5=3.25$ times as much, which agrees with the paper's 3.3. In wall-clock time the authors report a speedup of 2.8 to 4.1 (p. 5, Table 2).

The attention pair count alone falls by $(196/49)^2=16$. Point out that a learner who quotes only this number overstates the saving.

## 3. What the loss rewards

**Best prediction.** Among all functions of $(x_V,M)$, the squared error $\mathbb E\|x_M-\hat x\|^2$ is minimised by $\hat x=\mathbb E[x_M\mid x_V,M]$, provided second moments are finite.

*Proof.* Write $m=\mathbb E[x_M\mid x_V,M]$. Then $\mathbb E\|x_M-\hat x\|^2=\mathbb E\|x_M-m\|^2+\mathbb E\|m-\hat x\|^2$, since the cross term has conditional mean zero. The first term does not depend on $\hat x$. $\square$

The minimum loss is the conditional variance of the hidden pixels. If a hidden pixel is $+1$ or $-1$ with equal chance given what is visible, the best prediction is 0 with error 1. A sharp guess of $+1$ has error 2. Reconstructions are therefore blurred where the image is uncertain. A blurred output is what this loss asks for, and does not show that training failed.

**Where the information comes from (ours).** Let one visible bit and one hidden bit be $\pm1$ with equal chance, and equal with probability $q$. The best prediction is $(2q-1)$ times the visible bit, and the least error is $1-(2q-1)^2$.

| Agreement $q$ | Best prediction from a visible $+1$ | Least error |
| ---: | ---: | ---: |
| 0.5 | 0 | 1 |
| 0.75 | 0.5 | 0.75 |
| 0.9 | 0.8 | 0.36 |
| 1 | 1 | 0 |

The loss can fall only through dependence between regions. Independent patches would teach nothing.

**A constant encoder does not win (ours, appendix proof).** Suppose $f$ gives the same output for every image, and the mask is drawn independently of the image. The decoder then knows only the positions. By the result above its best output at position $i$ is the average patch $\mathbb E[x_i]$, and its loss is the average pixel variance. Any encoder that lets the decoder predict better than that must depend on the image. In the agreement objective of `representation`, a constant encoder has distance zero and is a perfect solution. This difference explains why MAE needs no negatives, teacher or stop-gradient to avoid *full* collapse.

The statement is limited in two ways. It rules out only the constant solution. Zhang et al. prove a related bound and find that MAE features can still occupy few dimensions. Adding a term that spreads the features raised the ImageNet linear probe from 55.4 to 58.5 for ViT-B and from 62.2 to 65.8 for ViT-L, with no change in fine-tuning ([p. 9, Table 1](https://arxiv.org/pdf/2210.08344#page=9)). And a useful solution is not guaranteed. A watermark repeated over all patches is predictable from any one of them, so the loss rewards encoding it.

**Why measure only the hidden patches.** The visible patches are inputs. Copying them needs no understanding of the rest. With error 0.8 on hidden patches and 0 on visible ones, the mean over all patches is 0.6 and hides part of the quantity of interest. Including them lowered accuracy by about 0.5% in MAE (p. 4) and from 82.8 to 81.7 in SimMIM (p. 6, Table 4).

## 4. Why three quarters are hidden

BERT hides 15% of tokens. For 196 patches, compute how often a hidden patch with four neighbours has all of them hidden as well. If $m$ patches are hidden, the probability is $\binom{m-1}{4}/\binom{195}{4}$ (ours).

| Ratio | Hidden | All 4 neighbours hidden | All 8 surrounding hidden |
| ---: | ---: | ---: | ---: |
| 15% | 29 | 0.0004 | 0.0000 |
| 40% | 78 | 0.023 | 0.0005 |
| 60% | 118 | 0.127 | 0.015 |
| 75% | 147 | 0.311 | 0.094 |
| 90% | 176 | 0.646 | 0.414 |

At 15% almost every hidden patch touches a visible one, and extending its colours and edges is often enough. At 75% nearly a third have no visible patch on any side. At 90% only 20 patches remain and may miss the object. This calculation makes the authors' redundancy argument concrete. It does not predict the best ratio.

**Measured effect for ViT-L** ([p. 4, Figure 5](https://arxiv.org/pdf/2111.06377#page=4)):

| Ratio | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 75% | 80% | 90% |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Fine-tuned | 83.2 | 83.4 | 83.4 | 84.7 | 84.9 | 85.0 | 84.9 | 84.9 | 84.5 | 83.0 |
| Linear probe | 54.6 | 58.9 | 61.7 | 67.0 | 69.9 | 71.8 | 73.2 | 73.5 | 71.8 | 66.1 |

The probe rises by 19 points up to 75%. Fine-tuning is nearly flat from 40% to 80%. The two measures would lead to different conclusions about how sensitive the method is.

**The pattern matters too.** Random masking at 75% gave 84.9 and 73.5. Hiding large blocks at 75% gave 82.8 and 63.9, and a regular grid gave 84.0 and 66.0 (p. 5, Table 1f). The grid is easier because every hidden patch has a visible neighbour.

**The best ratio depends on the method.** SimMIM keeps mask tokens in the encoder and uses a linear head. With mask squares of side 32, accuracy was good from 10% to 70% and best at 50% in its sweep ([p. 5, Table 1](https://arxiv.org/pdf/2111.09886#page=5)). Do not write that images need 75% masking in general.

## 5. Compared with two agreeing crops

| | Two views (SimCLR, DINO) | Hidden patches (MAE) |
| --- | --- | --- |
| Input per step | two or more augmented crops | one crop, a quarter of its patches |
| Target | another view's representation | pixels of the same image |
| Constant encoder | must be prevented | is not optimal |
| Who chooses the invariance | the augmentations | mostly nobody, apart from cropping |
| Without colour augmentation | large loss for SimCLR | no loss |
| Thrown away after training | projection head, or teacher | decoder |

**Augmentation.** MAE with no augmentation except a centre crop still reached 84.0 fine-tuned and 65.7 linear. Random resized crops gave 84.9 and 73.5, and adding colour jitter lowered both to 84.3 and 71.9 (p. 5, Table 1e). With cropping as the only augmentation, BYOL loses 13 points and SimCLR 28 on the linear probe, as He et al. quote (p. 6). The random mask changes at every step and makes new training examples by itself.

**Same image, different incentive (ours).** Return to the colour and shape example in `representation`. If the two views have different colours and the same shape, agreement rewards dropping colour. A masked model must predict the colour of the hidden half, and the visible half tells it. Reconstruction rewards keeping colour. Whether that is an advantage depends on the later task. A classifier that has to ignore colour will find it still present in the features.

**What the networks learn.** Park et al. compare the contrastive method MoCo v3 with SimMIM on ViT-B. The contrastive model attends more globally, relies on low spatial frequencies and gains most in its later layers. The masked model attends more locally, uses high frequencies and gains in early layers ([pp. 1-9](https://arxiv.org/pdf/2305.00729#page=1)). A weighted sum of the two losses did better than either (p. 9, Figure 12). This is a study of selected models and not a law about both families.

**Methods that combine them.** iBOT adds masked patches to DINO's self-distillation, so the target for a hidden patch is a teacher's output and not a pixel ([p. 4](https://arxiv.org/pdf/2111.07832#page=4)). DINOv2 builds on this pair of losses. The student meets both when reading `dino`.

## 6. Frozen and fine-tuned results

Keep the two columns apart. The *linear probe* freezes the encoder and trains one linear layer, as in `representation`. It asks whether classes are linearly separable already. *Fine-tuning* updates all weights with labels. It asks how good a starting point the encoder is. MAE's probe inserts a batch normalisation without learned scale before the linear layer (p. 11). State this when comparing probes.

**ImageNet, fine-tuned** (p. 7, Table 3):

| Pre-training | ViT-B | ViT-L | ViT-H |
| --- | ---: | ---: | ---: |
| None, He et al.'s recipe | 82.3 | 82.6 | 83.1 |
| DINO | 82.8 | | |
| MoCo v3 | 83.2 | 84.1 | |
| BEiT | 83.2 | 85.2 | |
| MAE | 83.6 | 85.9 | 86.9 |

All use ImageNet-1K images only, except that BEiT's tokeniser was trained on other data. ViT-L from scratch with the original recipe gives 76.5, and 82.5 with the authors' stronger one (p. 4), so quote gains against the strong baseline. Much of what looks like a gain from pre-training can come from the recipe.

**ImageNet, linear probe.** The order changes.

| Encoder | MAE or masked | Two views |
| --- | --- | --- |
| ViT-B, 224 | SimMIM 56.7 | MoCo v3 76.7, DINO 78.2 |
| ViT-L, 224 | MAE 75.1 after 1,600 epochs | MoCo v3 77.6 |

Sources: SimMIM p. 7, Table 6, and MAE pp. 6-7 with Figure 9. With one more block trained, MAE's ViT-L rises from 73.5 to 81.0, and with four blocks it leads MoCo v3 by 2.6 points (p. 7, Figure 9). The information was present but not in linear form. The probe is one test of a representation and not its value.

**Without any fine-tuning, later work widened the gap.** DINOv2's authors measured frozen MAE ViT-H/14 at 76.6 by linear probe and 49.4 by nearest neighbours, against 86.5 linear for their own ViT-g/14 ([p. 12, Table 4](https://arxiv.org/pdf/2304.07193#page=12)). The models differ in size and training data, so this is no controlled comparison of objectives.

**Transfer.** On COCO detection with ViT-L, box AP was 49.3 with supervised pre-training, 49.3 with MoCo v3, 53.3 with BEiT and 53.3 with MAE (p. 8, Table 4). On ADE20K segmentation, mean IoU was 49.9, 49.1, 53.3 and 53.6 in the same order (p. 8, Table 5). Both masked methods lead here, whichever target they predict. These also train the encoder on the new task.

**Choices inside MAE** (ViT-L, 800 epochs, p. 5, Table 1):

| Choice | Fine-tuned | Linear |
| --- | ---: | ---: |
| Decoder of 1 block | 84.8 | 65.5 |
| Decoder of 8 blocks | 84.9 | 73.5 |
| Pixels | 84.9 | 73.5 |
| Pixels normalised per patch | 85.4 | 73.9 |
| Discrete tokens as in BEiT | 85.3 | 71.6 |

A deeper decoder takes over work that is specific to pixels, so the encoder's last layer can stay more abstract. That is the authors' account. The tokeniser is not needed here. In BEiT's own ablation, however, replacing tokens by pixels lowered ViT-B from 82.86 to 81.04 (p. 8, Table 4). MAE and BEiT differ in masking, decoder and the place of mask tokens, so a target cannot be judged apart from the rest of the design.

**Better pictures are not better features.** SimMIM replaced its linear head by an inverse Swin-T or Swin-B. The reconstruction loss went down, and fine-tuning accuracy went from 82.8 to 82.4 and 82.5 (p. 5, Table 2). A two-layer head made no difference. Do not select an encoder by looking at its reconstructions.

**When to use which (synthesis).**

- Use masked pre-training when there will be labels for fine-tuning, when the later task is dense, or when the right invariances are unknown. The last case is an argument from the mechanism, and no experiment on it was read.
- Use a two-view method when features stay frozen and are compared by nearest neighbour or a linear layer.
- With a small labelled set and a good public encoder, start from that encoder.
- Reconsider the ratio and patch size for other data. The optimum follows its redundancy.

**Budget.** The paper's default is 800 epochs, and the probe still rose from 73.5 to 75.1 by 1,600 (p. 6, Figure 7). Each epoch shows the encoder only 25% of the patches. A two-crop method shows it 200% or more (p. 7). Epoch counts are therefore not a fair measure of cost between the families.

## 7. Limits of the explanation

- The conditional-mean theorem says what the optimal decoder outputs. It does not say which features the encoder must use to get there.
- No theory here derives object categories from pixel loss. Zhang et al. connect masked prediction to an implicit agreement between different masks of an image (pp. 4-5), under an assumption about the decoder that behaves as an approximate inverse. Present it as a partial account.
- Random masking keeps isolated visible patches throughout the image. Results for blocks are worse at the same ratio, so "75%" without the pattern is incomplete.
- All main numbers are for ImageNet images of centred objects.

## 8. Check yourself

1. **Where do the 147 missing positions return?** After the encoder and before the decoder, as copies of one learned vector plus their positions.
2. **What goes wrong if the decoder gets mask tokens without positions?** They are identical, so every hidden patch gets the same prediction. The best such prediction is the mean of the hidden patches given the visible ones.
3. **Why is a grey, blurred patch sometimes the optimal answer?** Squared error is least at the conditional mean of the possible patches.
4. **Does a constant encoder minimise the loss?** Only if the visible patches say nothing about the hidden ones. Otherwise a predictor that uses them does better.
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

`bert`, `vit`, `simclr` and `dino` exist. Register the others in `src/sources.json` with an `opened` date.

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
- No textbook treatment was opened. The subject is newer than the standard texts used elsewhere, and the original papers carry it.
