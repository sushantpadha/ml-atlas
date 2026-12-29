### embeddings

**Essence.** A token id is a name, so a network must begin with one free vector per name. When a score is an inner product of two such vectors, training fits a rank-$d$ factorisation of a table of log co-occurrence statistics, and tokens used in similar contexts receive similar vectors.

**Question.** How does a string become vectors, and why should those vectors come to mean anything?

**Main result.** Score "token $v$ follows $u$" by $e_u^\top w_v$ and train softmax cross-entropy. If $d$ does not restrict the score matrix, the optimum is $\log p(v\mid u)+c_u$. With $k$ negative samples from the unigram distribution, it is $\mathrm{PMI}(u,v)-\log k$ (Levy and Goldberg). Proof: treat each score as free and set its derivative to zero, giving $x=\log(a/b)$ for $a\log\sigma(x)+b\log\sigma(-x)$. With smaller $d$ the result is a weighted low-rank fit. Unseen pairs send the optimum to $-\infty$.

**Sections.**
1. Introduction and history: Bengio et al. (2003), word2vec (2013), subwords (2016).
2. Segmentation and the vocabulary: characters, words and subwords trade sequence length against vocabulary size and rare units.
3. Byte pair encoding: the merge algorithm, worked by hand, fixes the ids.
4. The embedding matrix: ids carry no order, so use one-hot vectors. Lookup is a matrix product, and the gradient reaches only the rows present.
5. Embeddings as factorised co-occurrence: the main result, then a small SVD example.
6. Geometry and analogies: what the factorisation predicts about neighbours.
7. The output matrix and weight tying: the same argument at the other end. In a model with no layers, tying forces symmetric scores, which bigrams violate.
8. Continuous inputs: a patch needs a projection and no table.
9. Evidence, then limits: one vector per type, frequency effects, tokeniser failures.

**Appendix.** Unigram segmentation, hierarchical softmax, GloVe and RAND-WALK.

**Neighbours.** Covers `tokens`, `tokenisers`, `bpe`, `word2vec`. `softmax` owns the output rank bottleneck and sampled softmax. `infonce` owns the density-ratio proof for a list of candidates. `vit` owns patch size. `tokenisers` keeps normalisation, byte fallback and unigram models.

**Sources.**
- Murphy (`pml-book`), PDF pp. 735-742, sec. 20.5: LSA, PMI, word2vec, GloVe, RAND-WALK. Also p. 56, sec. 1.5.4.4, for BPE. Bishop 2006 has no treatment.
- `bengio03` pp. 3-6: learned table and motivation. `mikolov13` pp. 2-4, sec. 2: skip-gram and negative sampling.
- `levygoldberg14` pp. 3-5, secs. 3.1-3.3: theorem. Pp. 7-8, sec. 5: tests, where SGNS still wins on analogies.
- `bpe` p. 3, sec. 3.2: algorithm. `unigram` pp. 3-4: comparison.
- `presswolf` pp. 2-5: tying and its evidence.

**Open points.**
- The no-layer softmax result is our bridge from word2vec to language models. Find a published source, probably Elhage et al. (2021), or mark it as ours.
- word2vec samples negatives from the unigram distribution to the power 3/4, which changes the shift. Levy and Goldberg's main formula uses the plain unigram.
- The usual analogy test excludes the query words, which flatters the result. Find the critique.
- Credit BPE compression to Gage (1994), and its use for words to Sennrich et al.
- Do not say a deep transformer's table factorises PMI. The theorem covers the shallow model.

### positions

**Essence.** Self-attention without a mask commutes with permutations of its tokens, so order must be supplied. If a bilinear score may depend on position only through the offset, position must act on queries and keys through powers of one matrix. Requiring lengths to be preserved makes that matrix a rotation, which is RoPE.

**Question.** What can attention not distinguish, and which ways of adding position give scores that depend on relative distance?

**Main result.** Let $P_m$ act on queries and $S_n$ on keys, with $P_0=S_0=I$, and require $P_m^\top S_n=G(n-m)$ for all integers. Setting $m=0$ and then $n=0$ gives $S_n=G(n)$ and $P_m^\top=G(-m)$. So $G(a+b)=G(a)G(b)$ and $G(n)=A^n$. If the maps preserve length, $A$ is orthogonal and splits into plane rotations and signs $\pm1$. The change of basis is absorbed by $W_Q$ and $W_K$, leaving only the frequencies to choose. Without length preservation, $A$ may also decay or grow, as in xPos.

**Sections.**
1. Introduction and history: recurrence and convolution had order built in.
2. Permutation equivariance: proof for attention and for the per-token MLP, hence for the stack.
3. What a causal mask reveals: one layer still ignores the order of earlier tokens, but prefix size leaks. This limits the claim that position is always needed.
4. Absolute encodings: the learned table and sinusoids. The sinusoidal product $\sum_i\cos\omega_i(m-n)$ is a stationary kernel.
5. Cross terms: adding content destroys that property inside the score.
6. Relative scores: an additive bias $b(n-m)$ (Shaw, T5, ALiBi), the simplest repair.
7. Rotary encoding: the main result, then the block form and its cost.
8. Choosing the frequencies: resolution, period and aliasing.
9. Length generalisation: extrapolation, interpolation, and evidence that disagrees.
10. Limits and open questions.

**Appendix.** NTK-aware scaling and YaRN, two-dimensional RoPE, pairing conventions in code.

**Neighbours.** Covers the core of `rope`, which needs no survey of its own. Its page keeps frequency scaling, two-dimensional forms and implementation. `kernel-approximation` owns Bochner's theorem. `long-context` owns usable context. `vit` owns grid interpolation. `kv-cache` uses the fact that rotated keys can be stored.

**Sources.**
- Murphy, PDF pp. 558-559, sec. 15.5.3: sinusoids. Nothing on RoPE, and no second textbook.
- `attention` p. 6, sec. 3.5: sinusoids and the learned tie. `shaw` pp. 2-5: relative terms.
- `rope` pp. 4-6, secs. 3.2 and 3.4.1: original derivation. P. 8, sec. 3.4.3: decay claim.
- `yun-universal` p. 4, theorems 2 and 3: what position adds to expressivity.
- `alibi` pp. 3-6: extrapolation. `haviv` pp. 3-5: no encoding. `kazemnejad` pp. 4-6: contrary evidence and theorem 1. `interpolation` pp. 4-5 and `yarn` pp. 4-6: extension.

**Open points.**
- RoFormer proves its two-dimensional solution and generalises by blocks. Search for a published version of the group argument before calling it ours.
- RoFormer's "long-term decay" bounds a sum. It does not make individual scores decay.
- Murphy says attention is permutation invariant. The layer is equivariant, and only a pooled output is invariant.
- ALiBi extrapolates well in perplexity, but does poorly on the tasks of Kazemnejad et al. Keep the two measures apart.
- T5 and xPos were not opened.

### block

**Essence.** A transformer block alternates two kinds of update to a table of tokens by features. Attention mixes rows with weights computed from the data, the MLP changes each row by one shared nonlinear function, and both add their result to a running sum.

**Question.** Why these parts, in this arrangement, and what fails when one is removed?

**Main result.** With its attention weights held fixed, a head maps $X$ to $A_mXW_V^mW_O^m$, a Kronecker product of a token map and a feature map. A layer of $h$ heads is therefore a linear map of Kronecker rank at most $h$, and the MLP acts as the same function on every row. Proof: split $W_O$ into strips and vectorise. This fixes the role of each part. One head uses the same weights for every feature, several heads relax this, and the nonlinearity lies in the MLP, the norms and the computation of the weights. Yun et al. (theorem 2) show the combination is enough: such stacks approximate any continuous permutation-equivariant map on a compact set in $L^p$, $p<\infty$.

**Sections.**
1. Introduction and history: the 2017 encoder layer, then what changed.
2. Token mixing and feature mixing: the two axes and notation.
3. Multi-head attention as a sum of Kronecker products: main result, parameter and operation counts.
4. The position-wise MLP: why averages of values are not enough, with an example. Width and gating.
5. Residual updates: unrolling gives a sum of all updates, which prevents the collapse proved in `attention`.
6. Placement of normalisation: pre-LN keeps an identity path, post-LN rescales it. Xiong et al. give the gradient orders.
7. Expressive power: Yun's theorem and the roles in its proof.
8. Parameters, operations and activation memory: $12d^2$ per standard block.
9. Variants: RMSNorm, SwiGLU with the $2/3$ width rule, parallel sublayers.
10. Evidence: ablations, head pruning, norm placement. Limits.

**Appendix.** Sketch of Yun's construction, MLPs as key-value memories, head reshape test.

**Neighbours.** Covers `heads`, `transformer-mlp`, `rmsnorm`, `swiglu`. Move the core of `masks` to `gpt`, with a paragraph on padding here. `heads` needs no survey: `attention` has the rank limit and head-count experiment, this chapter has the algebra, `vit` the convolution theorem and `structured` the pruning. Its page keeps the reshape and what trained heads do, including induction heads. `initialisation` owns residual gradients and layer norm.

**Sources.**
- Murphy, PDF pp. 557-561, secs. 15.5.2-15.5.5: block and comparison with CNNs and RNNs. P. 481, sec. 13.4.4: residuals.
- `attention` pp. 3-5 and 9: original and ablations.
- `yun-universal` pp. 4-8: theorem and proof. `dong-rank` p. 6: what skips prevent.
- `prenorm` p. 5, theorem 1. `glu` pp. 2-3. `rmsnorm` pp. 3-4. `ffnmemory` pp. 2-6.
- `prunedheads` pp. 3-7: heads after training.

**Open points.**
- The Kronecker form appears in Elhage et al. (2021), not opened. Credit it. We checked the identity numerically.
- Kronecker rank concerns fixed weights. The whole layer is not linear.
- Check which normalisation and depth Yun's construction assumes. It proves existence at impractical depth and says nothing about training.
- Theorem 1 of Xiong et al. is at initialisation, for the last layer, under strong assumptions.
- GPT-2 did not invent pre-LN. Xiong et al. (p. 5) list earlier systems.

### gpt

**Essence.** Any distribution over sequences factorises into next-token conditionals. A causal mask lets one network compute all $N$ of them in one pass, so maximum likelihood on raw text becomes ordinary classification with $N$ labels per sequence.

**Question.** How can a transformer define a probability for a whole text, learn it without labels and then produce text?

**Main result.** If output $t$ depends only on $x_{\le t}$, the softmax outputs $p_\theta(x_{t+1}\mid x_{\le t})$ multiply to a normalised distribution over sequences of fixed length, for every $\theta$. Normalisation follows by summing from the last token backwards. One pass on shifted input gives the exact log-likelihood, and its expected negative is $H(p)+\mathrm{KL}(p\Vert p_\theta)$. The minimum is the true conditional. Causality follows by induction over layers, since masked attention, per-token MLPs and per-token norms each preserve it. Sampling token by token then draws exactly from $p_\theta$.

**Sections.**
1. Introduction and history: Shannon, n-grams, neural and recurrent models, GPT-1 to GPT-3.
2. The chain rule and maximum likelihood: the objective, before any architecture.
3. Causal masking: the leak without it, the triangle, the main result.
4. Training on shifted sequences: loss, teacher forcing, perplexity, a worked example.
5. The GPT architecture: embeddings, blocks, output matrix, parameter count.
6. Masked language modelling: BERT gives up the factorisation for two-sided context. What each can compute.
7. Generation as ancestral sampling: exact, but errors feed back.
8. The most probable sequence: why the mode is a different goal. The empty-translation result is the evidence. Link to `decoding`.
9. Prompting and in-context learning: tasks as conditionals, with GPT-2 and GPT-3 evidence.
10. Limits: contamination, likelihood against usefulness, order of factorisation.

**Appendix.** Termination and distributions over all finite strings, BERT's 80/10/10 corruption, dataset details.

**Neighbours.** Covers `bert` and should take the core of `masks`. Make `decoding` its own survey, covering `decoder-sampling`: its subject is choosing from a known distribution (beam search, temperature, truncation, minimum Bayes risk), a separate argument with its own literature. If that is rejected, sections 7 and 8 grow. `cross-entropy` owns the KL identity, `chinchilla` scaling, `kv-cache` fast generation.

**Sources.**
- Murphy, PDF p. 539, sec. 15.2.4: teacher forcing. Pp. 567-574, sec. 15.7: BERT and causal models. P. 131, sec. 3.6.1.2: Markov models. Bishop, sec. 13.1: Markov models only.
- `bengio03`: neural language model. `gpt1` p. 3, sec. 3.1. `gpt2` pp. 2-5 and 8-9 (overlap). `gpt3` few-shot sections.
- `bert` pp. 4 and 12: objective and corruption.
- `catemptytongue` p. 3, table 1: exact search returns the empty translation for 51.8% of sentences. `nucleus` pp. 5-7, sec. 4.3.

**Open points.**
- The result needs fixed length or an end token reached with probability one. Find a source for the second case.
- "Teacher forcing causes exposure bias" is disputed. The maximum-likelihood objective is still consistent.
- BERT's conditionals need not come from one joint distribution. Check Wang and Cho (2019) and their correction before citing.
- The empty-translation result concerns one translation model. Do not extend it to all language models.
- Shannon's papers were not opened.

### vit

**Essence.** Cut an image into patches, treat them as tokens, and an ordinary transformer encoder becomes an image classifier. It assumes far less about images than a convolution, and data, augmentation or a teacher must supply what the assumption did.

**Question.** What does a convolutional network know about images in advance, and what does it cost to learn that instead?

**Main result.** Cordonnier et al., theorem 1: multi-head self-attention with $K^2$ heads and suitable relative position encodings of dimension at least 3 can express any $K\times K$ convolution, for up to $\min(d_h,d_{\text{out}})$ output channels. Proof idea: each head concentrates on one offset through a quadratic position score, and its value and output matrices hold the kernel weights for that offset. So, in that setting, attention contains convolution. The difference lies in what training prefers from finite data, and this predicts a gap that shrinks as data grows.

**Sections.**
1. Introduction and history: attention inside CNNs, attention on pixels, then ViT.
2. Locality and weight sharing: what convolution fixes, and translation equivariance.
3. Patches as tokens: $N=HW/P^2$. Halving $P$ gives 4 times the tokens and 16 times the attention scores.
4. The Vision Transformer: shapes, class token or mean pooling, parameter count.
5. Attention can express convolution: the main result.
6. Inductive bias and sample size: the prediction, then ViT's data experiment.
7. Replacing data by augmentation and regularisation: DeiT and Steiner et al. weaken the claim that ViT needs hundreds of millions of images.
8. Position and resolution: learned two-dimensional structure and interpolation.
9. Hierarchical and hybrid variants: Swin, convolutional stems, ConvNeXt.
10. Evidence at equal compute: ConvNets match ViTs in one large study. Limits.

**Appendix.** Proof details, resizing arithmetic, attention maps, class token ablation.

**Neighbours.** Covers DeiT's training recipe. The page `deit` keeps the distillation token, since it depends on Part 5. `block` owns the encoder, `positions` the encodings, `embeddings` the patch projection as an input map. `convolution` owns the operation. `clip` and `dino` own other training signals.

**Sources.**
- Murphy, PDF pp. 561-563, secs. 15.5.5-15.5.6: comparison and ViT. Chapter 14 for CNNs. Bishop, sec. 5.5.6: weight sharing.
- `vit` pp. 3-4, sec. 3.1: model and bias. Pp. 6-8, secs. 4.3-4.5: data, compute, inspection. Pp. 17-18: pooling and position ablations.
- `cordonnier-conv` pp. 3-5, theorem 1 and proof; p. 7, table 1: CIFAR-10.
- `deit` pp. 9 and 15: results and ablations. `howtotrainvit` pp. 5-7.
- `convnext`; `convnets-scale` pp. 1-3: the challenge.

**Open points.**
- Theorem 1 assumes relative encodings on pixels. ViT adds absolute embeddings to patches. Look for a version covering patches before applying it to ViT.
- Softmax reaches a one-offset head only in a limit. Check how the proof handles exactness.
- ViT's dataset comparison also changes labels and schedule. The JFT subset experiment (sec. 4.3) is cleaner.
- JFT-300M is private, so the key experiment cannot be repeated outside Google.
- "Attention sees globally, so it is better" is not supported by these results.

### kv-cache

**Essence.** In a causal model, new tokens never change the internal states of old ones, so past keys and values can be stored and reused exactly. This turns generation from an arithmetic problem into a memory problem, and the size of the cache per sequence then governs both batch size and speed.

**Question.** Why is generating a token slow on hardware that processes a prompt quickly, and which changes to attention help?

**Main result.**
- *Exact reuse.* If every operation at position $t$ depends only on positions $\le t$, and weights and position assignments are fixed, appending a token leaves all earlier keys and values unchanged. Induction over layers. Total attention scores for $T$ tokens fall from order $T^3$ to order $T^2$.
- *Bandwidth ceiling.* Let a decode step read $W$ bytes of weights and $C$ bytes of cache for each of $b$ sequences, at bandwidth $\beta$. Then throughput is at most $b\beta/(W+bC)<\beta/C$. Batching shares the weights but never the cache. Memory $M$ also requires $b\le(M-W)/C$. So once batches are large, only a smaller $C$ helps.

**Sections.**
1. Introduction and history: incremental decoding, Shazeer (2019).
2. Causal invariance and exact reuse: first result.
3. Cache size: $2Lh_{kv}d_h$ numbers per token, worked for a 7B model.
4. Prefill and decode: the same network with different ratios of arithmetic to memory traffic.
5. The bandwidth ceiling: second result, which sets the target for the rest.
6. Sharing keys and values: MQA, then GQA as the interpolation.
7. Low-rank caches: MLA, why absorbing the up-projections avoids rebuilding keys, and why RoPE needs a separate path.
8. Bounding the length: rolling windows and attention sinks.
9. Comparison table: bytes per token, quality, conversion cost.
10. Limits: quantised caches, eviction, quality evidence. Fixed-size state links to `linear-attention`.

**Appendix.** Shazeer's operation counts, checkpoint conversion, MLA in full.

**Neighbours.** Covers `mqa`, `gqa`, `mla`, `prefill-decode` and only the rolling cache of `sliding-window`. `linear-attention` owns how far windows reach. `roofline` owns the performance model. `paged-attention`, `continuous-batching` and `speculative-decoding` own serving. `gpt` proves causality, which is restated here.

**Sources.**
- Hennessy and Patterson, PDF pp. 339-342, sec. 4.3: roofline. No book covers the cache, and Murphy omits it.
- `mqa` pp. 3-6, secs. 2.3-3.1: memory-to-arithmetic ratios $n/d$ and $n/(dh)$. P. 8, table 1: BLEU 26.7 to 26.5.
- `gqa` pp. 1-4. `deepseekv2` pp. 7-9, sec. 2.1. `mistral` pp. 2-3.
- `palminference` pp. 2-3, sec. 2: measured trade-offs and a 3 TB cache example.
- `attn-sinks` pp. 2-6: a plain window fails, sinks repair it.

**Open points.**
- The throughput formula is simple and probably published, perhaps in the JAX scaling book. Find it. It ignores overlap, on-chip caches and communication, and is an upper bound.
- "Exact" means exact in real arithmetic. Batched kernels can change the last bits.
- Bidirectional attention, batch statistics and re-indexed positions all break reuse.
- MLA's table uses $d_c=4d_h$. Its quality comparison is by its authors.
- The graph puts MQA, GQA and MLA in Part 3 but this chapter in Part 7. Move it forward, or make those pages link ahead.

### linear-attention

**Essence.** Softmax attention must keep every past key, because its similarity has no finite exact factorisation. Replace the similarity by $\phi(q)^\top\phi(k)$ and the past collapses into a matrix of fixed size, updated once per token. The layer becomes a recurrent network, with both its speed and its limited memory.

**Question.** Can attention avoid the $N^2$ comparisons, and what must it give up?

**Main result.** With $S_t=S_{t-1}+\phi(k_t)v_t^\top$ and $z_t=z_{t-1}+\phi(k_t)$, causal kernel attention is $y_t^\top=\phi(q_t)^\top S_t/\phi(q_t)^\top z_t$, provided the denominator is positive. Cost is $O(N)$ in length with constant state. The price: a model whose state takes $|\mathcal S|$ values copies a uniform string of length $L$ over $D$ symbols with probability at most $|\mathcal S|/D^L$, since each state yields one output (Jelassi et al., theorem 2.7). The exponential kernel escapes because its Gram matrix on $N$ distinct points has rank $N$.

**Sections.**
1. Introduction and history: fast weights (1990s), sparse patterns (2019), linear attention (2018-2020), state space models.
2. Restricting the pairs: the natural first proposal. Windows reach $L(w-1)$ tokens back after $L$ layers. Strides and global tokens shorten paths.
3. Exchanging the order of summation: what associativity needs, and why softmax blocks it.
4. Linear attention as a recurrence: first half of the main result.
5. Choosing the feature map: ELU+1, and Performer's positive random features with their variance.
6. The capacity of a fixed state: second half, plus interference between keys.
7. Forgetting: a decay $S_t=\gamma S_{t-1}+\cdots$, then data-dependent decay.
8. State space models: the same recurrence reached from linear systems. Selection, and the duality of Mamba-2.
9. Hybrids: a few exact layers restore recall.
10. Evidence, table and limits, including the hardness of approximating softmax.

**Appendix.** HiPPO, S4 kernels and discretisation, the Performer variance proof, BigBird's theorems.

**Neighbours.** Covers `state-space-models`, `hybrids`, `sparse-attention` and the reach of `sliding-window`. `state-space-models` deserves a longer satellite for discretisation, S4 and parallel scans, though not a survey. `kernel-approximation` owns random features. `flashattention` keeps softmax exact. `attention` already shows the reordering, so start from the recurrence.

**Sources.**
- Murphy, PDF pp. 563-567, sec. 15.6: taxonomy. Bishop, sec. 13.3: linear dynamical systems.
- `linear-kath` pp. 3-5, secs. 3.2-3.4. `shen-efficient` pp. 3-5: earlier factorisation. `schlag` pp. 2-6: fast weights and capacity.
- `performer` pp. 3-6, lemmas 1-2. `alman-song` p. 3, theorems 1.3-1.4.
- `jelassi` p. 4, theorem 2.7. `zoology` pp. 4-8: recall in practice.
- `mamba` pp. 5-7; `mamba2` pp. 13-18; `s4` pp. 3-6.
- `sparse` pp. 3-5, `longformer` pp. 3-4, `bigbird` pp. 5-6. `lra`: an early benchmark.

**Open points.**
- Credit is shared: Schmidhuber (1992) for the update, Shen et al. for the reordering, Katharopoulos et al. for the causal RNN form.
- Theorem 2.7 bounds states, so real-valued state needs a precision assumption.
- The hardness result assumes SETH, $d$ of order $\log n$ and entries of order $\sqrt{\log n}$. It is not unconditional.
- Mamba-2's duality does not cover every state space model. State its restriction.
- Asymptotic linear cost can be slower at ordinary lengths. Require wall-clock evidence.

### moe

**Essence.** A mixture of experts stores many MLPs but runs only a few for each token, which separates the number of parameters from the arithmetic per token. The saving is real only if tokens spread evenly over experts, and training by itself pushes the other way.

**Question.** How can a model hold more parameters without paying to use them all, and what makes the choice of parameters learnable?

**Main result.** With $E$ experts and $k$ active, MLP parameters grow as $E$ and arithmetic as $k$.
- *Imbalance.* When $n$ tokens are routed, step time follows the busiest expert. With capacity $c\,nk/E$, overflow is dropped or delayed. Even uniform random routing with mean load $\mu$ and $c=1$ overflows a fraction of about $1/\sqrt{2\pi\mu}$: 5.0% at $\mu=64$, against 0.13% at $c=1.25$ (Poisson).
- *Why imbalance grows.* An unselected expert receives no gradient. For the classical mixture likelihood the gate gradient is $g_i-r_i$, prior minus responsibility, so an expert that explains the data better gains more of it.

**Sections.**
1. Introduction and history: Jacobs et al. (1991), hierarchical mixtures, Shazeer et al. (2017), Switch.
2. The mixture likelihood: gates, responsibilities, and why this loss makes experts compete where a squared error on the blended output makes them cooperate.
3. Sparse gating: top-$k$ selection, with the cost separation.
4. Gradients through a discrete choice: what is trained and what is not.
5. Load and capacity: the first part of the result.
6. Balancing: importance and load losses, Switch's loss, bias adjustment in DeepSeek-V3.
7. Design choices: $k$, expert size, shared experts, routed layers.
8. Communication and memory: all parameters must be stored and tokens must travel.
9. Evidence: scaling, equal-compute comparisons, and what experts specialise in.
10. Limits: hash routing nearly matches learned routing, so how much does the router learn?

**Appendix.** EM for mixtures of experts, noisy top-$k$ load estimate, Poisson calculation, distillation to dense models.

**Neighbours.** Covers the core of `expert-parallel`, whose page keeps the all-to-all exchange and placement. `block` owns the MLP. `chinchilla` owns scaling laws. `kv-cache` owns decoding, where MoE saves weight traffic only while a batch leaves some experts unused.

**Sources.**
- Bishop, PDF pp. 692-694, sec. 14.5.3, and Murphy, PDF pp. 491-494, sec. 13.6.2: the classical model.
- `jacobs91` pp. 1-4: competition against cooperation (OCR, check equations by eye).
- `sparsemoe` pp. 3-5 and 13: gating and balance. Without balancing losses, perplexity is 39.8, against about 35.6 with them (p. 13).
- `switch` pp. 5-8 and 11-15. `gshard` pp. 4-6. `deepseekmoe` pp. 5-7. `deepseekv3` p. 9, eq. 16. `mixtral`: expert analysis.
- `moe-scaling` pp. 5-10: gains shrink as the base model grows. `hashlayers` pp. 5-8: fixed routing.

**Open points.**
- Modern layers sum gated outputs inside a network, so the 1991 likelihood argument does not transfer directly. Hard selection does the separating. Say this explicitly.
- We derived the Poisson figures and checked them numerically. Real routing is correlated within a sequence, so overflow is worse.
- On WikiText-103 hashing beats Switch with the small dictionary (11.58 against 11.67) and loses with the large one (32.32 against 31.76). Report both.
- "Seven times faster" in Switch is time to a fixed quality against T5-Base.
- The scaling limits of Clark et al. come from fixed data and early routers. Look for a later study that revises them.
- "Experts are subject specialists" has weak support.
