# Progress

`main` has 176 chapters, 64 done and 112 drafted, covering Parts 1 and 3 to 8 and the first tour stops. Phases, in order:

1. **Spine.** Complete. `docs/SPINE.md` plans all 48 unwritten chapters of Parts 4, 8 and 5 in ten batches and maps the other 187 chapters (`docs/briefs/spine.md`).
2. **Build.** Complete. Astra edited and Claude Sonnet drafted those chapters (`docs/briefs/build.md`).
3. **Review.** Complete. Opus, Sol and Gemini reviewed the new chapters and nine hard older ones. Astra made the final edit of 20 and Opus of 37 (`docs/briefs/review.md`).
4. **Rewrite.** Every chapter becomes a survey paper with numbered sections, most important first. The pilot of `svm`, `attention` and `infonce` is running, and the owner approves it before wave 1 (`docs/briefs/rewrite.md`, issue #4).
5. **Practice.** Prediction prompts, connections and exercises (`docs/briefs/practice.md`). Lower priority, on request.
6. **Mega map.** See issue #3.

Phases 1 to 3 ran on their own under `docs/briefs/coordinator.md`. The rest of Parts 0 and 2 stays deferred until requested.

The Opus UI cleanup is finished on `ui-cleanup`. Chapters load one at a time, and the service worker still caches all of them at install. The main bundle went from 6,417 kB to 903 kB (gzip 1,005 kB to 274 kB). New readers start in the Attention → Modern LLMs view (`src/views.ts`). Ticks no longer write back old progress or rebuild the chapter. A second pass set chapter text to 17px on desktop and 16px on phones, shrank the desktop header and side panels, and gave phones larger touch targets, a map outline that scrolls with the page and passage notes by touch. `checks/reader.mjs` covers these changes and is part of `npm run browser`.

Gradients passed autograd, central differences, the tangent-step check and visual review. The six-chapter revision commit also passed the full browser and build checks in a fresh clone.

The first revision pass added a prediction and two linked review bullets to each finished chapter. Browser tests cover hidden answers, the reveal and the tour handoff. Keep future revision passes separate.

Matrix multiplication passed the independent math review after clarifying the retrieval directions. PyTorch verified each cell and the effect of moving along each input axis.

Dot products passed angle, distance and ranking checks. The adjustable projection works across all four browser configurations.

The shapes chapter passed numerical, browser and reviewer checks. A clean clone at 64d21f0 also passed npm ci and npm run check with AIML_VENV_PATH set.

The tour introduction uses invented unit vectors. Verified both retrieval directions, the rotation invariant, the soft loss reduction and the first tour handoff. The starter tasks remain unsolved.

Map and reader built. Chrome passed offline reload, chapter note and backup restoration at both widths and in both themes. Passage notes and section progress passed the same round trip with the scaling chapter. Its PyTorch, autograd and reviewer checks passed after aligning the slider with the text.

Phase 1 complete. Validated the graph, tour closure, source IDs and generated table. Added notation, initial readings and design notes. Chapter evidence, timeline dates and browser checks follow in their respective units.

Phase 2 complete. Two full chapters passed technical and teaching reviews with corrections. Verified the map at both zoom densities, read and annotated offline, and restored progress in both themes at 390 and 1440 px. Checked examples and gradients on CPU. No GPU benchmarks ran. Next, write the optional tour in order.

Part 3 draft report. All 27 remaining Part 3 chapters are drafted on branch duet/part3-attention, one commit each, with a final commit for corrections. Every chapter script and the full check pass on CPU. Reviews in docs/reviews list the sources opened and the claims to double-check. Not done: npm run browser, visual inspection and the fresh reviewer passes. Give single-chapter reviews to rope, mla and linear-attention. The heads, block and vit chapters stop short of a runnable A0 solution.

Part 7 draft report. All 39 Part 7 chapters are drafted on branch duet/part7-frontier, one commit each, plus a few small commits for figure labels and this note. Every chapter script and the full check pass on CPU. Figures were rendered at 390 and 1440 pixels and checked for overlapping labels. Sources were read through a web fetch tool and not as PDFs, so check quoted table values against the papers. Not done: npm run browser and the fresh reviewer passes. Give single-chapter reviews to policy-gradients, grpo and dpo. Reopen every source of frontier-today, because its claims stop at 29 December 2026.

Part 1 draft report. All 22 Part 1 chapters are drafted on branch duet/part1-classical, one commit each, plus a commit for corrections. Every chapter script and the full check pass on CPU. Figures were rendered at 390 pixels in the dark theme and 1440 pixels in the light theme and checked for overlapping or clipped labels. Bishop was read as a PDF and Dive into Deep Learning as markdown. Other papers and the CS229 notes were read through a web fetch tool, so check their quoted values. Not done: npm run browser and the fresh reviewer passes. The figures of discriminative-generative, boosting, bias-variance-tradeoff and double-descent come from seeded simulations. Their scripts compare the page with recomputed curves, so a PyTorch version with other random numbers will fail them on purpose.

Part 6 draft report. All 33 requested Part 6 chapters are drafted on branch duet/part6-gpus, one commit each, plus commits for corrections and a merge of main. The ten bare-basics nodes stay planned. The files of accumulation first appear in the commit for effective-batch, and its metadata follows in its own commit. Every chapter script and the full check pass on CPU. Static figures were rendered once outside the site to look for overlaps. Papers and vendor pages were read through a web fetch tool, so check quoted values against the originals. Not done: npm run browser, any run on a GPU, and the fresh reviewer passes. Untested GPU samples are labelled in the chapters. Give single-chapter reviews to flashattention and flashattention-backward.

<!-- generated -->

## 0. Mathematics

Chapter | Tour | Status | Commit
---|---|---|---
Shapes, batching and broadcasting | 2 | done | a3057cf
Vectors and dot products as similarity | 3 | done | 44acac4
Matrices as maps and matmul as many dot products | 4 | done | 62c401a
Projections |  | planned | -
Least squares |  | planned | -
Eigenvectors |  | planned | -
Singular value decomposition |  | planned | -
Low-rank approximation |  | planned | -
Gradients | 5 | done | :/Derive steepest descent and test where a gradient step overshoots
Chain rule and Jacobian-vector products | 31 | planned | -
Curvature and conditioning |  | planned | -
Random variables | 6 | planned | -
Expectation | 7 | planned | -
Variance | 14 | planned | -
Gaussians |  | planned | -
Bayes' rule |  | planned | -
Sampling | 8 | planned | -
Monte Carlo estimates | 48 | planned | -
Entropy | 10 | planned | -
Cross-entropy | 11 | planned | -
KL divergence | 54 | planned | -
Maximum likelihood | 12 | planned | -
Priors and MAP |  | planned | -
Statistical bias and variance |  | planned | -
Gradient descent and SGD | 9 | planned | -
Momentum | 74 | planned | -
Adam | 75 | planned | -
AdamW | 76 | planned | -
Learning rate warmup | 77 | planned | -
Learning rate decay | 78 | planned | -

## 1. Classical ML

Chapter | Tour | Status | Commit
---|---|---|---
The model, loss and optimizer recipe | 13 | drafted | :/Name the three decisions behind every training loop
Linear regression | 15 | drafted | :/Fit a line and see why the leftover stands at a right angle
Ridge regression |  | drafted | :/Charge for large weights and shrink the weak directions first
Lasso regression |  | drafted | :/Put a corner in the penalty and let weights reach zero
Logistic regression | 21 | drafted | :/Let a line predict log odds and charge for confident mistakes
Softmax regression | 22 | drafted | :/Share one unit of belief among classes and let the classes be sentences
Discriminative and generative models |  | drafted | :/Guess a late ferry by two roads and race them on little data
Naive Bayes |  | drafted | :/Add up the evidence of single words and see it counted twice
Gaussian discriminant analysis |  | drafted | :/Draw a bell for each class and find a straight border
SVMs and margins |  | done | :/Derive the SVM margin from the distance between class hulls
Kernels | 23 | done | :/Complete the kernels survey chapter
Kernel approximation |  | drafted | :/Rewrite the kernels introduction and split two chapters off
Neural tangent kernels |  | drafted | :/Rewrite the kernels introduction and split two chapters off
Kernel regression, Nadaraya-Watson | 24 | drafted | :/Average the neighbours by distance and recognise attention
Nearest neighbours |  | drafted | :/Classify by asking the closest examples and count what one vote costs
Metric learning |  | drafted | :/Squeeze the brightness axis until the right photo is closest
K-means |  | drafted | :/Move two buoys to the average of their boats until nobody switches
Expectation-maximization |  | drafted | :/Split each bird between two species and refit until it settles
Principal component analysis |  | drafted | :/Keep the direction that spreads the shadows and lose the least
Decision trees |  | drafted | :/Try every first question about the wind and keep the best
Boosting |  | drafted | :/Fit each new stump to the mistakes and stop in time
Train and test error | 43 | drafted | :/Judge a model on questions it has never helped to choose
Bias-variance tradeoff |  | drafted | :/Send many crews to one sea floor and split their error in two
Double descent |  | drafted | :/Walk past the point of perfect fit and watch the error fall again

## 2. Deep networks

Chapter | Tour | Status | Commit
---|---|---|---
MLPs as learned features | 16 | planned | -
Backprop and autodiff | 32 | planned | -
Activations and saturation | 17 | planned | -
Initialisation and variance | 18 | planned | -
Convolution |  | planned | -
LeNet |  | planned | -
AlexNet and the 2012 shift |  | planned | -
VGG |  | planned | -
Inception |  | planned | -
Residual connections | 33 | planned | -
Batch norm |  | planned | -
Layer norm | 34 | planned | -
Regularisation |  | planned | -
Data augmentation |  | planned | -
Word2vec |  | planned | -
RNNs |  | planned | -
LSTMs |  | planned | -
Sequence to sequence models |  | planned | -
Bahdanau attention |  | planned | -
Autoencoders |  | planned | -
VAEs |  | planned | -
GANs |  | planned | -
Diffusion models |  | planned | -

## 3. Attention and transformers

Chapter | Tour | Status | Commit
---|---|---|---
Tokens | 19 | drafted | :/Draft tokens as the rows a transformer compares
Embeddings | 20 | drafted | :/Turn token ids into learned rows and trace their gradients
Attention as a soft lookup | 25 | done | :/Complete the attention survey chapter
Why we divide by the square root of d_h | 26 | done | e754ce5
Multi-head attention | 27 | drafted | :/Show what a second attention head can reach that one cannot
Causal and padding masks | 28 | drafted | :/Hide future and padded tokens before the softmax
Position information | 29 | drafted | :/Give attention an order with learned and wave positions
The transformer MLP | 30 | drafted | :/Bend each token with the transformer MLP and count its weights
The pre-LN transformer block | 35 | drafted | :/Assemble the pre-LN block and measure what post-LN erases
Vision Transformer | 36 | drafted | :/Read an image with a class token and size ViT-Base
BERT |  | drafted | :/Train on both sides of a gap with masked tokens
GPT |  | drafted | :/Train a causal decoder on every next token at once
Tokenisers |  | drafted | :/Cut text reversibly and search for the cheapest pieces
Byte pair encoding |  | drafted | :/Learn subword pieces by merging frequent pairs
Decoding |  | drafted | :/Show where greedy decoding misses the best sequence
Sampling strategies |  | drafted | :/Reshape and cut the next token distribution
RoPE |  | done | :/Rotate queries and keys so scores see only the offset
RMSNorm |  | drafted | :/Keep the scale and drop the mean with RMSNorm
SwiGLU |  | drafted | :/Gate the MLP and keep its size fixed
Multi-query attention |  | drafted | :/Shrink the decoding cache by sharing keys and values
Grouped-query attention |  | drafted | :/Group query heads and convert a trained model by averaging
Multi-head latent attention |  | done | :/Cache one latent vector and absorb the key rebuild
Sliding-window attention |  | drafted | :/Limit attention to a window and follow its reach
Sparse attention |  | drafted | :/Connect distant tokens in two hops with sparse links
Linear attention |  | done | :/Regroup attention sums with a kernel that factors
State space models |  | drafted | :/Carry history in a linear state and merge its steps
Attention and state space hybrids |  | drafted | :/Mix a few attention layers into a state space stack
Mixture of experts |  | drafted | :/Route tokens to a few experts and count what they cost

## 4. Contrastive learning

Chapter | Tour | Status | Commit
---|---|---|---
Representation learning | 38 | done | :/Draft Batch 1 of Part 4
Triplet loss |  | done | :/Draft Batch 1 of Part 4
InfoNCE | 39 | done | :/Complete the InfoNCE survey chapter
Temperature | 40 | done | :/Draft Batch 1 of Part 4
SimCLR |  | done | :/Draft Batch 1 of Part 4
MoCo |  | done | :/Draft Batch 1 of Part 4
CLIP and its two towers | 41 | done | :/Draft Batch 2 of Part 4
Zero-shot classification | 42 | done | :/Draft Batch 2 of Part 4
Top-1 and recall at K | 44 | done | :/Draft Batch 2 of Part 4
Web pairs and false negatives | 46 | done | :/Draft Batch 2 of Part 4
SigLIP |  | done | :/Show that SigLIP's bias helps only when it starts near the prior odds
Vision-language models |  | done | :/Explain why LLaVA fits the projection first and when the image goes unused

## 5. Model compression

Chapter | Tour | Status | Commit
---|---|---|---
Where the parameters go | 49 | done | :/Explain why weights and MACs separate before counting a block
Soft labels | 52 | done | :/Motivate temperature by the probability it frees for the wrong classes
The squared temperature factor | 55 | done | :/Draft Batch 5 of Part 5
Distillation families | 53 | done | :/Give the reason each distillation loss does or does not see a rotation
FitNets and feature matching | 59 | done | :/Open FitNets with the depth limit that output losses hit
Attention transfer |  | done | :/Say why attention transfer drops the channel index before defining the map
Relational distillation |  | done | :/Explain what the angle loss adds when distances already fix every angle
Contrastive representation distillation |  | done | :/Derive the information bound that lets the CRD critic train the student
Decoupled distillation |  | done | :/Explain the wrong-class weight as the second of two decisions
The DeiT distillation token |  | done | :/Motivate the distillation token by the compromise one output forces
Patient and consistent teachers |  | done | :/Explain why a shared view makes every crop a valid comparison
Self-distillation and DINO |  | done | :/Explain why DINO's averaged teacher helps and when its settings collapse
Sequence distillation |  | done | :/Derive why one teacher string is a biased target for sequence distillation
Forward and reverse KL |  | done | :/Show with logit gradients why reverse KL is slow to recover a missed mode
On-policy distillation |  | done | :/Separate the gradient on-policy distillation follows from the coupled one
Reasoning traces |  | done | :/Motivate rationales as a second target that is absent at test time
Magnitude pruning |  | done | :/Derive when magnitude tracks a unit's contribution and what sparse storage saves
Structured pruning | 50 | done | :/Separate the quality and speed results for pruned heads and derive the gate score
Learnable masks | 51 | done | :/Explain why stretching and clipping gives a gate exact zeros and a gradient
Lottery tickets |  | done | :/State how the lottery ticket mask, metric and training cost are defined
Affinity mimicking | 56 | done | :/Say what the hard CLIP loss discards and how the affinity temperature was chosen
Weight inheritance | 57 | done | :/Show why text loses depth and image loses width before stating the rule
Progressive compression | 58 | done | :/Cost staged compression with the paper's batch and a forward-only teacher
Comparing CLIP distillation methods | 60 | done | :/Explain why the two CLIP distillation rankings need not conflict
MobileCLIP |  | done | :/Explain why teacher embeddings can be cached and what a replay must match
Number formats |  | done | :/Motivate floating point spacing before deriving it
Post-training quantisation |  | done | :/Derive when clipping an outlier pays and why bit width decides it
Quantisation-aware training |  | done | :/Justify the straight-through slope and compare it with post-training results
LoRA |  | done | :/Show what the rank limit does to the first LoRA step

## 6. GPUs and memory

Chapter | Tour | Status | Commit
---|---|---|---
Throughput and latency | 63 | planned | -
CPU and GPU | 64 | planned | -
SIMT execution | 65 | planned | -
Warps and SMs | 66 | planned | -
The GPU memory hierarchy | 67 | drafted | :/Divide the A100 memory by thread and reorder passes to save traffic
Bandwidth in numbers | 71 | drafted | :/Turn bandwidth into a floor under run time and time a copy
Arithmetic intensity | 72 | drafted | :/Count operations per byte and let the tile size set the ratio
The roofline model | 73 | drafted | :/Bound a kernel by two limits and predict a measured knee
CUDA kernels |  | planned | -
CUDA blocks and grids |  | planned | -
Shared memory |  | planned | -
GPU synchronisation |  | planned | -
Occupancy |  | drafted | :/Count the warps that hide a trip to device memory
Coalesced access |  | drafted | :/Count the packets a warp fetches for each index pattern
Naive matmul |  | planned | -
Matmul tiled for caches |  | planned | -
Matmul tiled for GPUs |  | drafted | :/Share matrix tiles inside a thread block and choose the tile width
Tensor cores |  | drafted | :/Explain matrix units by the inputs they reuse
Mixed precision | 68 | drafted | :/Freeze a float16 weight and keep a master copy
Loss scaling |  | drafted | :/Slide float16 gradients into range by scaling the loss
Activation checkpointing | 69 | drafted | :/Replay groups of layers to shrink the activation peak
Gradient accumulation | 70 | drafted | :/Build one optimiser step from several microbatches
Effective batch and contrastive negatives | 79 | drafted | :/Recover the missing negatives from cached embedding gradients
Attention reads and writes |  | drafted | :/Count every trip that ordinary attention makes to memory
The matrix that does not fit |  | drafted | :/Show that the score matrix outgrows every fast memory
Tile attention |  | drafted | :/Tile the two products of attention and leave the softmax out
The softmax obstacle |  | drafted | :/Reduce the softmax obstacle to one missing number per tile
Online softmax |  | done | c71ff2b
FlashAttention |  | done | :/Assemble FlashAttention and time one tile against the hardware
FlashAttention backward |  | done | :/Rebuild attention patches in the backward pass from two numbers
FlashAttention-2 |  | drafted | :/Find the three gaps left after the traffic was gone
FlashAttention-3 |  | drafted | :/Overlap softmax with products and rotate before rounding to 8 bits
After FlashAttention-3 |  | drafted | :/Count cycles per unit to compare attention kernels after version 3
Triton |  | drafted | :/Write a fused softmax and a tiled attention kernel in Triton
torch.compile |  | drafted | :/Fuse a chain of operations and count the graph breaks
Profiling GPU work |  | drafted | :/Find the limit by asking three questions in order
GPU interconnects |  | drafted | :/Price each path out of a GPU in missed operations
Collective communication |  | drafted | :/Follow a sum around a ring and split it into two halves
Data parallelism |  | drafted | :/Average gradients across copies and count tokens per GPU
Tensor parallelism |  | drafted | :/Cut an MLP across GPUs so that one sum closes the block
Pipeline parallelism |  | drafted | :/Count the empty slots in a pipeline of layers
Expert parallelism |  | drafted | :/Send tokens to the GPUs that hold their experts
ZeRO |  | drafted | :/Put the optimiser between the two halves of an all-reduce
Fully sharded data parallelism |  | drafted | :/Gather one layer at a time from slices on eight GPUs

## 7. Scale and frontier models

Chapter | Tour | Status | Commit
---|---|---|---
Pretraining data |  | drafted | :/Follow web text through its filters and find near copies
Kaplan scaling laws |  | drafted | :/Fit a straight line to loss and predict a model nobody trained
Chinchilla compute allocation |  | drafted | :/Slide along a fixed budget and find the Chinchilla valley
Scaling after Chinchilla |  | drafted | :/Count the served tokens and train a smaller model for longer
Emergent abilities debate |  | drafted | :/Grade one smooth model twice and make a skill appear to jump
Training compute by year |  | drafted | :/Weigh a training run by its arithmetic in two independent ways
FLOPs per dollar |  | drafted | :/Turn a training bill into work per dollar and follow the budgets
Power and energy |  | drafted | :/Turn GPU hours into gigawatt hours and separate power from energy
Algorithmic progress |  | drafted | :/Shift the loss curve left and call the distance algorithmic progress
What compute jumps enabled |  | drafted | :/Split a compute jump into chips, time and speed before crediting it
Supervised fine-tuning |  | drafted | :/Grade the answer tokens and teach a model to reply
Reward models |  | drafted | :/Fit one score per answer from who beat whom
Policy gradients |  | done | :/Push sampled answers by their advantage and climb the average reward
PPO |  | done | :/Reuse a batch of samples and stop when it is used up
RLHF |  | drafted | :/Chase a learned score on a leash and watch the true score turn
DPO |  | done | :/Read the reward out of the policy and drop the reward model
Constitutional methods |  | drafted | :/Let a model judge under written rules and cap its confidence
Chain of thought |  | drafted | :/Give a model scratch paper and count the layers it buys
Self-consistency |  | drafted | :/Let forty samples vote and see when the crowd is wrong
Verifiers |  | drafted | :/Pick one right answer out of many and meet the traps
Process rewards |  | drafted | :/Mark every line of a solution and find the weak step
Search over reasoning |  | drafted | :/Explore partial solutions and cut the branches that cannot win
RL on verifiable rewards |  | drafted | :/Reward answers with a program and find the problems that teach
GRPO |  | done | :/Grade each answer against its siblings and drop the critic
Test-time compute |  | drafted | :/Spend compute on the answer and ask when a bigger model is cheaper
The o1 generation |  | drafted | :/Separate what was published about o1 from what was guessed
The R1 generation |  | drafted | :/Read an open reasoning recipe and price it
Reasoning after R1 |  | drafted | :/Compare later reasoning models by score, effort and tools
KV cache |  | drafted | :/Keep old keys and values because the past does not change
Prefill and decode |  | drafted | :/Time one pass against two limits and split serving into two phases
Continuous batching |  | drafted | :/Swap requests between decoding steps and fill the idle slots
Paged attention |  | drafted | :/Give the cache out in small blocks and let answers share them
Speculative decoding |  | drafted | :/Let a small model guess ahead and repair what the target rejects
Long context |  | drafted | :/Pay for long prompts in memory, squared work and recall
Agents and tool use |  | drafted | :/Put a model in a loop that acts, and count what each step risks
Model evaluation |  | drafted | :/Ask how a score was computed and how much of it is luck
Benchmark contamination |  | drafted | :/Ask whether the model has seen the exam
Interpretability |  | drafted | :/Separate what a network contains from what it uses
The frontier today |  | drafted | :/Date the frontier and mark what nobody has published

## 8. TinyCLIP

Chapter | Tour | Status | Commit
---|---|---|---
A tour of TinyCLIP | 1 | done | 64d21f0
Read the TinyCLIP paper | 61 | done | :/State what TinyCLIP's tables hold fixed and where its weights come from
Trace the official code | 62 | done | :/Explain what the soft loss charges for when teacher and student share a checkpoint
A0. Attention and a ViT block | 37 | done | :/Show a wrong axis order that keeps the A0 output shape
A1. Zero-shot CIFAR | 45 | done | :/Bound how little one exchanged class name moves accuracy in A1
Data. COCO and Flickr30k | 47 | done | :/Quantify the split leak and the gallery effect in the Data task
Plan a small experiment | 80 | done | :/Correct the memory ledger and name the shared scale as a confound
Read the results | 81 | done | :/Derive paired noise and the break-even query count for a distilled student
