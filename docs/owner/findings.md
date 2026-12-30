# Findings from cleaning the chapter-plans

The owner put corrections first. The reading order, chapter mergers and proof locations below are editorial decisions awaiting implementation. Elsewhere the labels give recommendations. **Yes** means do it, **Later** means it can wait, and **No** means leave it out. Line numbers are those of the text on 2026-12-30. A path such as `variance.mdx:41` is in `book/chapters/`.

## Reading order

The [Parts 0 to 3 proposals](https://github.com/sushantpadha/ml-atlas/issues/10) predate the migration. Keep the changes already in the plans. The tour now puts `chain` and `backprop` before `activations` and `initialisation`, `variance` before `sgd`, and `monte-carlo` before `learned-masks`. The LLM path already puts `kv-cache` between `gpt` and `mqa`.

- **Yes** Teach KL before InfoNCE and soft labels. Both use it before its current tour stop.
- **Yes** Keep the worked example of kernel regression on the tour. Make the full theory of kernels optional.
- **Yes** Put the cache budget before the attention variants that shrink it. Check the prerequisite links as well as the fixed LLM path.

## Chapters to merge or drop

All of these are planned and unwritten.

- **Yes** Drop `least-squares`. `linear` proves all of it.
- **Yes** Drop `statistical-bias-variance`. Its main result is identity 4 at `variance.mdx:41`. `bias-variance-tradeoff` then needs `variance` instead, and the link at `variance.mdx:249` goes.
- **Yes** Merge `bahdanau-attention` into `seq2seq`. `attention` already has the alignment, the additive score and its cost, and the experiment on sentence length. The annotations and the decoder update have no other home. The `sameIdea` edge of `attention` moves to `seq2seq`.
- **Yes** Fold `projections` into `dot` and `linear`. Derive the closest point on a line in `dot`. In `linear`, link that argument and show what changes for a column space. Keep an example where the fitted values are unique and the coefficients are not.
- **Yes** Introduce LeNet in `alexnet` as the earlier example of convolution and subsampling.
- **Yes** Keep `vgg` and `inception` separate. Each has a separate calculation worth teaching. VGG compares stacks of small filters with one large filter. Inception shows how reducing the channel count changes the cost of several parallel filters.

## Text changes that correct an error

- **Yes** `flashattention.mdx:71-78`: the traffic Theta(N d_h + N^2) of standard attention needs M >= d_h^2, up to constants. Below that, with N much larger than d_h, ordinary matrix products need more than N^2 accesses. The text allows d_h <= M.
- **Yes** `magnitude.mdx:18`: say "equal and positive". With equal negative curvatures the ranking reverses.
- **Yes** `infonce.mdx:1`: the abstract promises two reasons why the gain falls short of mutual information, and experiments on the length of the list. `infonce-bound` now holds both. Cut the promise and link it.
- **Yes** `representation.mdx:1`: say "so training needs a further mechanism, such as comparing different images or a slowly moving teacher." BYOL and SimSiam do not compare different images. Lines 20, 22 and 47 need the same limit to contrastive methods.
- **Yes** `throughput.mdx:102`: link `sgd`, section `batch-size`, for the trade between batch size and progress towards a loss. `effective-batch` is about contrastive negatives.
- **Yes** `sampling.mdx:171`: link `noise` for negatives that are in fact matches, not `infonce`.
- **Yes** `sliding-window.mdx:70`: link only `long-context` for how far windows retrieve. `linear-attention` does not discuss it.
- **Yes** `sparse-attention.mdx:59`: say only that `linear-attention` avoids pairwise scores. It has no comparison with sparse patterns.
- **Yes** `naive-matmul.mdx:45`: write section 9.2.1 of the guide for 10.2.1. `coalescing` has it right.
- **Yes** `reasoning-after-r1.mdx:13`: say that the nine experts are distilled on-policy (Kimi K3, section 4.1.3). The `sameIdea` edge to `on-policy` rests on this.
- **Yes** `positions.mdx:113`: delete it. It repeats line 109, which belongs to the code block.
- **Yes** `ppo.mdx:52`: name the sum as generalised advantage estimation and cite Schulman et al. (2015), p. 5.
- **Yes** `clip.mdx:263`: call the section "Transfer accuracy". It holds no scaling results.
- **Yes** `zero-shot.mdx:154`: call the appendix "Transfer, scaling, written words and the modality gap".
- **Later** `ppo.mdx:9`: link Kakade and Langford (2002).
- **Later** `reward-models.mdx:7`: open Bradley and Terry (1952) and link it. Nobody has opened it yet.

## Text changes that cut a repeated proof

The chapter that keeps the proof is named in each item.

- **Yes** `block.mdx:366-372`: cut the count of multiplications and the crossover at N = 2d, and link `redundancy`, which derives both (`redundancy.mdx:15-41`). Keep the 12d^2 weights, which `bert` uses, and the activation memory.
- **Yes** `checkpointing.mdx:38-46`: cut the second proof of the segment count and link `backprop`, which proves it at lines 310-312.
- **Yes** `block.mdx:54-58`: cite `positions` for the permutation equivariance of attention (`positions.mdx:17-27`), and prove only the stack.
- **Yes** `block.mdx:168-177`: cut the two-unit solution of exclusive or, which `transformer-mlp` has. Keep the corollary at lines 164-166, since `transformer-mlp.mdx:9` needs it, and the memory appendix, since `transformer-mlp.mdx:103` sends readers there.
- **Yes** `transformer-mlp.mdx:7`: keep the example of two flags, cut the proof that no affine function computes it, and link `#/mlp/affine`.
- **Yes** `metric-learning.mdx:90-102`: cut FaceNet's LFW result in line 90 and its mining in lines 94-102, and link `triplet`. Keep the unit-length sentences in line 90, all of line 92 and Hermans in line 102. `triplet.mdx:61` has the 99.63% but not the 98.87%.
- **Yes** `logistic.mdx:309-311`: cut the Efron and Ng-Jordan comparisons to a sentence each and link `discriminative-generative`, which holds both. Move the figure at line 313 there, since that chapter lacks it.
- **Yes** `data-parallel.mdx:113-120`: cut the section on gathers and link `clip`, section `sharding` (`clip.mdx:428-436`).
- **Yes** `generalisation.mdx:298`: cut the risk formula of the minimum-norm fit. `double-descent.mdx:43` keeps it.
- **Yes** `trees.mdx:122-126` and `bias-variance-tradeoff.mdx:64`: cut the variance formula for correlated averages to a link to `variance`, which proves it at line 115.
- **Yes** `monte-carlo.mdx:39`: cut the proof of the unbiased sample variance. `variance` owns it.
- **Yes** `sgd.mdx:402`: cut the variance of sampling without replacement. `variance` owns it.
- **Yes** `heads.mdx:110-116` and `block.mdx:478-485`: shorten the reports of head pruning and link `structured` (`structured.mdx:185-192`).
- **Yes** `warps.mdx:5`: cut how threads are numbered into warps and link `simt`, which owns it at line 27.
- **Yes** `gpu-tiled-matmul.mdx:41-45`: cut the derivation of 2n^3/b and link `arithmetic-intensity`.
- **Yes** `formats.mdx:46-48`: shorten the passage on the FP32 master copy and link `#/precision/vanish`.
- **Yes** `cuda-blocks.mdx:56`: shorten the barrier rule and link `synchronisation`.
- **Yes** `gpt.mdx:546-553`: move the table of corruption results to `bert`, whose line 83 has fewer of them.
- **Yes** `initialisation.mdx:152-162`: move the ELU and SELU rows to the table of `activations`, section `choice`. Then cut the "Use and cost" column and link that section. Keep the weight variances.
- **Yes** `initialisation.mdx:166`: cut the soft threshold of the lasso. `activations.mdx:69` keeps it.
- **Yes** `cross-entropy.mdx:142`: cut the triangle example. `kl` owns it.
- **Yes** `gpt.mdx:160` and `block.mdx:66`: shorten the point about masking after the softmax and link `masks`, which has it at line 25.
- **Yes** `block.mdx:401`: cut the rows that repeat `rmsnorm.mdx:25`.
- **Yes** `block.mdx:129`: cut the two tokens (3,1) and (5,7). `heads.mdx:7` keeps them.
- **Later** `factorisation.mdx:201`: once `low-rank` is written, link it for the truncation theorem and keep the case of weighted inputs. Keep the proof in `pca`, which its variance result needs.
- **Later** `kernel-approximation.mdx:13`: once `low-rank` is written, link it for the Eckart-Young theorem.
- **Later** `mqa.mdx:3-9`: shorten the size of the cache and link `kv-cache`.
- **Later** `block.mdx:425` and `swiglu.mdx:39-43`: both give the "divine benevolence" remark and a Mistral width. Keep them in `swiglu`.
- **Later** `reverse-kl.mdx:22`: link `#/cross-entropy/direction`, which states the same support conditions.
- **Later** `inheritance.mdx:64`: link `#/structured/shared` for the normalisation over kept channels.
- **Later** `noise.mdx:62`: link `#/infonce/length`, which derives the chance that a negative collides.
- **Later** `evaluation.mdx:27`: link `monte-carlo` for the standard error. `results.mdx:29` repeats the variance of a paired difference, but it needs it for seeds.

## Topics the text lacks

- **Yes** `embeddings`: co-occurrence factorisation and PMI, which the old plan had as the main result. The planned `word2vec` could own them. Also analogies and geometry, symmetric scores under weight tying, unigram tokens, hierarchical softmax and GloVe. See `book/packs/part-2-notes.md`.
- **Yes** `noise`: captions that do not describe their image. The text gives them one sentence, and `clip` sends the reader there for them.
- **Yes** `gpu-tiled-matmul`: a proof of the lower bound on traffic, the schedule that attains it, and the history of blocked algorithms. `cache-tiled-matmul`, section `which`, states the bound without proof. See `book/packs/part-6-notes.md`.
- **Yes** `moe`: the mixture likelihood and responsibilities, gradients through a discrete choice, design choices and communication cost.
- **Yes** `policy-gradients`: the baseline of least variance, and the improvement bound behind a KL limit. See `book/packs/part-7-notes.md`. Also pathwise gradients and the discounted infinite horizon.
- **Yes** `positions`: that scores depending only on the offset force rotations. See `book/packs/positions.md`. Also how to choose frequencies, length generalisation, relative biases beyond one sentence, and 2D positions.
- **Later** `linear`: misspecification, leverage and overparameterised regression. The pack has the research.
- **Later** `rlhf`: the law for how far a learned and a true reward rise at a small KL distance, the KL bound for best-of-n, and what a reward fitted to disagreeing labellers ranks. See `book/packs/part-7-notes.md`. Also Plackett-Luce rankings.
- **Later** `grpo`: a group update in closed form, what division by the spread does to the weights of prompts, and how far a checker exploit can grow. See `book/packs/part-7-notes.md`.
- **Later** `linear-attention`: restricting which pairs are scored, the choice of feature map and the variance of random features, forgetting, and the hardness of approximating softmax.
- **Later** `decoding`: typical sequences, the hardness of finding the best string, the sampling error of Bayes risk, and exact depth-first search.
- **Later** `flashattention`: a proof that its traffic is optimal (Saha and Ye), the block-sparse variant, and the bound with fast matrix multiplication. See `book/packs/part-6-notes.md`.
- **Later** `generalisation`: the stability bound for smooth non-negative losses. Section 5 of the pack has it.
- **Later** `chinchilla`: a proof that the best split of a budget is unique. See `book/packs/part-7-notes.md`.
- **Later** `logistic`: the equations of the high-dimensional regime, as an appendix. The text gives their results only.
- **Later** `roofline`: energy, and the worked counts for coalescing and occupancy. See `book/packs/roofline.md`.
- **Later** `soft-labels`: a table of gradients at finite temperature in the appendix. The pack has it.
- **Later** `vit`: what the attention maps show.
- **Later** `mle`: likelihood ratio tests. The pack says no source was opened.
- **No** `gradients`: vanishing and exploding gradients. The text has clipping and sends the reader to `initialisation` and `residual`, which own the rest.

## Source records to remove

**Yes** to all. No chapter, plan, pack or script mentions these, and each looks like a wrong link from an old search.

- `arxiv0401081`, `arxiv0410063`, `arxiv0410068`: pure mathematics
- `core82480337`: knot theory
- `core82737229`: infectious diseases
- `filesej884401`: science education in Thailand
- `zenodoarticle`: Japanese magic
- `iscaarchiveli14c`: physical load in speech
- `peng2022prospective`: session recommendation
- `hosseini2021ordinal`: dividing goods
- `mindsoptimal`: hardware design
- `link000`, `webwayback`: broken links

## Other

- **Later** Verify the titles of 16 more records: `bsini142`, `homeplatt1999`, `ronan2006`, `suiflam`, `peoplebaur`, `gallicaf540`, `openreviewpdf`, `kexue8130`, `kexue8265`, `onlineonline`, `researchgate261667190`, `scholarshipviewcontent`, `x1864023344435380613`, `circinii`, `mcnprequest` and `openreviewverifying`. `link000` and `webwayback` are unverified too.
- **Later** Some older files named `paper.pdf` in `library/papers/`, such as those of `amari98` and `cox58`, are saved web pages. `tools/sources.py missing` does not count them as copies.
- **No** `cpu-gpu.mdx:28` is tour stop 69 and uses the bound that `roofline` teaches at 78. It states the bound itself, and a `needs` would make a cycle.

## Two cuts from the rewrites

A sample of eight of the 83 rewritten chapters found two omissions. Restore the warning in `embeddings` to check token ids against the training vocabulary. Leave the further reading in `gradients` for later. It pointed to OpenStax section 4.6 and Dive into Deep Learning.
