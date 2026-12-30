# Progress

1. **Review.** Take the `drafted` chapters through the [review brief](briefs/review.md), from Part 7 down to Part 1.
2. **Strict review.** Work through [issue #9](https://github.com/sushantpadha/ml-atlas/issues/9) in the same order.
3. **TinyCLIP prerequisites, alongside.** Write the `planned` chapters that have a tour number, from their packs or the [spine](SPINE.md). Then expand the short pages for gradients, linear regression, logistic regression, generalisation and position information into the surveys their packs plan.
4. **On request.** Other planned chapters, and the [practice brief](briefs/practice.md).

The table below comes from [the chapter ledger](status.json). Run `npm run progress` after changing the ledger.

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
Chain rule and Jacobian-vector products | 31 | drafted | :/Carry a perturbation through a network by the chain rule
Curvature and conditioning |  | planned | -
Random variables | 6 | drafted | :/Draft the chapters on random variables, expectation and variance
Expectation | 7 | drafted | :/Draft the chapters on random variables, expectation and variance
Variance | 14 | drafted | :/Draft the chapters on random variables, expectation and variance
Gaussians |  | planned | -
Bayes' rule |  | planned | -
Sampling | 8 | drafted | :/Save recovered probability drafts
Monte Carlo estimates | 48 | drafted | :/Save recovered probability drafts
Entropy | 10 | drafted | :/Save recovered probability drafts
Cross-entropy | 11 | drafted | :/Draft the cross-entropy chapter
KL divergence | 54 | drafted | :/Draft the KL divergence chapter
Maximum likelihood | 12 | drafted | :/Draft the maximum likelihood chapter
Priors and MAP |  | planned | -
Statistical bias and variance |  | planned | -
Gradient descent and SGD | 9 | drafted | :/Draft the stochastic gradient descent chapter
Momentum | 74 | drafted | :/Save recovered momentum and decay drafts
Adam | 75 | drafted | :/Draft the Adam chapter
AdamW | 76 | drafted | :/Save recovered AdamW and warmup drafts
Learning rate warmup | 77 | drafted | :/Save recovered AdamW and warmup drafts
Learning rate decay | 78 | drafted | :/Save recovered momentum and decay drafts

## 1. Classical ML

Chapter | Tour | Status | Commit
---|---|---|---
The model, loss and optimizer recipe | 13 | drafted | :/Name the three decisions behind every training loop
Linear regression | 15 | drafted | :/Fit a line and see why the leftover stands at a right angle
Ridge regression |  | drafted | :/Charge for large weights and shrink the weak directions first
Lasso regression |  | drafted | :/Put a corner in the penalty and let weights reach zero
Logistic regression | 21 | drafted | :/Let a line predict log odds and charge for confident mistakes
Softmax regression | 22 | drafted | :/Integrate the first survey batch for TinyCLIP and GPT
Discriminative and generative models |  | drafted | :/Guess a late ferry by two roads and race them on little data
Naive Bayes |  | drafted | :/Add up the evidence of single words and see it counted twice
Gaussian discriminant analysis |  | drafted | :/Draw a bell for each class and find a straight border
SVMs and margins |  | reviewed | :/Derive the SVM margin from the distance between class hulls
Kernels | 23 | done | :/Complete the kernels survey chapter
Kernel approximation |  | done | :/Complete the kernel approximation and tangent kernel chapters
Neural tangent kernels |  | done | :/Complete the kernel approximation and tangent kernel chapters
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
MLPs as learned features | 16 | drafted | :/Leave out the MLP figure until its file is committed
Backprop and autodiff | 32 | drafted | :/Derive the adjoint recursion and bound the cost of a gradient
Activations and saturation | 17 | drafted | :/Save partly finished activation and residual chapters
Initialisation and variance | 18 | drafted | :/Derive the scale that keeps signals and gradients through depth
Convolution |  | planned | -
LeNet |  | planned | -
AlexNet and the 2012 shift |  | planned | -
VGG |  | planned | -
Inception |  | planned | -
Residual connections | 33 | drafted | :/Save partly finished activation and residual chapters
Batch norm |  | planned | -
Layer norm | 34 | drafted | :/Draft layernorm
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
Attention as a soft lookup | 25 | reviewed | :/Complete the attention survey chapter
Why we divide by the square root of d_h | 26 | reviewed | e754ce5
Multi-head attention | 27 | drafted | :/Show what a second attention head can reach that one cannot
Causal and padding masks | 28 | drafted | :/Hide future and padded tokens before the softmax
Position information | 29 | drafted | :/Give attention an order with learned and wave positions
The transformer MLP | 30 | drafted | :/Bend each token with the transformer MLP and count its weights
The pre-LN transformer block | 35 | drafted | :/Integrate the first survey batch for TinyCLIP and GPT
Vision Transformer | 36 | drafted | :/Integrate the second TinyCLIP survey batch
BERT |  | drafted | :/Train on both sides of a gap with masked tokens
GPT |  | drafted | :/Integrate the first survey batch for TinyCLIP and GPT
Tokenisers |  | drafted | :/Cut text reversibly and search for the cheapest pieces
Byte pair encoding |  | drafted | :/Learn subword pieces by merging frequent pairs
Decoding |  | drafted | :/Show where greedy decoding misses the best sequence
Sampling strategies |  | drafted | :/Reshape and cut the next token distribution
RoPE |  | reviewed | :/Rotate queries and keys so scores see only the offset
RMSNorm |  | drafted | :/Keep the scale and drop the mean with RMSNorm
SwiGLU |  | drafted | :/Gate the MLP and keep its size fixed
Multi-query attention |  | drafted | :/Shrink the decoding cache by sharing keys and values
Grouped-query attention |  | drafted | :/Group query heads and convert a trained model by averaging
Multi-head latent attention |  | reviewed | :/Cache one latent vector and absorb the key rebuild
Sliding-window attention |  | drafted | :/Limit attention to a window and follow its reach
Sparse attention |  | drafted | :/Connect distant tokens in two hops with sparse links
Linear attention |  | reviewed | :/Regroup attention sums with a kernel that factors
State space models |  | drafted | :/Carry history in a linear state and merge its steps
Attention and state space hybrids |  | drafted | :/Mix a few attention layers into a state space stack
Mixture of experts |  | drafted | :/Route tokens to a few experts and count what they cost

## 4. Contrastive and multimodal learning

Chapter | Tour | Status | Commit
---|---|---|---
Representation learning | 38 | reviewed | :/Draft Batch 1 of Part 4
Triplet loss |  | reviewed | :/Draft Batch 1 of Part 4
InfoNCE | 39 | done | :/Complete the InfoNCE survey chapter
Temperature | 40 | reviewed | :/Draft Batch 1 of Part 4
What does the InfoNCE bound measure? |  | drafted | :/Split contrastive proofs and move visual self-distillation into Part 4
SimCLR |  | reviewed | :/Draft Batch 1 of Part 4
MoCo |  | reviewed | :/Draft Batch 1 of Part 4
Self-distillation and DINO |  | reviewed | :/Explain why DINO's averaged teacher helps and when its settings collapse
Masked image modelling |  | drafted | :/Draft the masked image modelling chapter
CLIP and its two towers | 41 | reviewed | :/Integrate the first survey batch for TinyCLIP and GPT
Zero-shot classification | 42 | reviewed | :/Draft Batch 2 of Part 4
Top-1 and recall at K | 44 | reviewed | :/Draft Batch 2 of Part 4
Web pairs and false negatives | 46 | reviewed | :/Draft Batch 2 of Part 4
SigLIP |  | reviewed | :/Show that SigLIP's bias helps only when it starts near the prior odds
Vision-language models |  | reviewed | :/Explain why LLaVA fits the projection first and when the image goes unused

## 5. Model compression

Chapter | Tour | Status | Commit
---|---|---|---
Where the parameters go | 49 | reviewed | :/Explain why weights and MACs separate before counting a block
Magnitude pruning |  | reviewed | :/Derive when magnitude tracks a unit's contribution and what sparse storage saves
Lottery tickets |  | reviewed | :/State how the lottery ticket mask, metric and training cost are defined
Structured pruning | 50 | reviewed | :/Integrate the second TinyCLIP survey batch
Learnable masks | 51 | reviewed | :/Explain why stretching and clipping gives a gate exact zeros and a gradient
Factoring a deployed layer |  | drafted | :/Draft the factoring chapter
Soft labels | 52 | reviewed | :/Integrate the second TinyCLIP survey batch
The squared temperature factor | 55 | reviewed | :/Draft Batch 5 of Part 5
Distillation families | 53 | reviewed | :/Give the reason each distillation loss does or does not see a rotation
FitNets and feature matching | 59 | reviewed | :/Open FitNets with the depth limit that output losses hit
Attention transfer |  | reviewed | :/Say why attention transfer drops the channel index before defining the map
Relational distillation |  | reviewed | :/Explain what the angle loss adds when distances already fix every angle
Contrastive representation distillation |  | reviewed | :/Derive the information bound that lets the CRD critic train the student
Decoupled distillation |  | reviewed | :/Explain the wrong-class weight as the second of two decisions
The DeiT distillation token |  | reviewed | :/Motivate the distillation token by the compromise one output forces
Patient and consistent teachers |  | reviewed | :/Explain why a shared view makes every crop a valid comparison
Sequence distillation |  | reviewed | :/Derive why one teacher string is a biased target for sequence distillation
Forward and reverse KL |  | reviewed | :/Show with logit gradients why reverse KL is slow to recover a missed mode
On-policy distillation |  | reviewed | :/Separate the gradient on-policy distillation follows from the coupled one
Reasoning traces |  | reviewed | :/Motivate rationales as a second target that is absent at test time
Affinity mimicking | 56 | reviewed | :/Integrate the second TinyCLIP survey batch
Weight inheritance | 57 | reviewed | :/Show why text loses depth and image loses width before stating the rule
Progressive compression | 58 | reviewed | :/Cost staged compression with the paper's batch and a forward-only teacher
Comparing CLIP distillation methods | 60 | reviewed | :/Explain why the two CLIP distillation rankings need not conflict
MobileCLIP |  | reviewed | :/Explain why teacher embeddings can be cached and what a replay must match
Number formats |  | reviewed | :/Motivate floating point spacing before deriving it
Post-training quantisation |  | reviewed | :/Derive when clipping an outlier pays and why bit width decides it
Quantisation-aware training |  | reviewed | :/Justify the straight-through slope and compare it with post-training results

## 6. GPUs and memory

Chapter | Tour | Status | Commit
---|---|---|---
Throughput and latency | 63 | drafted | :/Tie latency to throughput by the number in flight
CPU and GPU | 64 | drafted | :/Bound the GPU to CPU ratio by peaks and bandwidths
SIMT execution | 65 | drafted | :/Count the lanes a divergent warp leaves idle
Warps and SMs | 66 | drafted | :/Draft warps, CUDA kernels and CUDA blocks
The GPU memory hierarchy | 67 | reviewed | :/Divide the A100 memory by thread and reorder passes to save traffic
Bandwidth in numbers | 71 | reviewed | :/Turn bandwidth into a floor under run time and time a copy
Arithmetic intensity | 72 | reviewed | :/Count operations per byte and let the tile size set the ratio
The roofline model | 73 | reviewed | :/Bound a kernel by two limits and predict a measured knee
CUDA kernels |  | drafted | :/Draft warps, CUDA kernels and CUDA blocks
Profiling GPU work |  | reviewed | :/Find the limit by asking three questions in order
CUDA blocks and grids |  | drafted | :/Draft warps, CUDA kernels and CUDA blocks
Shared memory |  | drafted | :/Stage a shared tile and count the reuse
GPU synchronisation |  | drafted | :/Stage a shared tile and count the reuse
Occupancy |  | reviewed | :/Count the warps that hide a trip to device memory
Coalesced access |  | reviewed | :/Count the packets a warp fetches for each index pattern
Naive matmul |  | drafted | :/Write the threadwise and cache-tiled matrix products
Matmul tiled for caches |  | drafted | :/Write the threadwise and cache-tiled matrix products
Matmul tiled for GPUs |  | reviewed | :/Share matrix tiles inside a thread block and choose the tile width
Tensor cores |  | reviewed | :/Explain matrix units by the inputs they reuse
Mixed precision | 68 | reviewed | :/Freeze a float16 weight and keep a master copy
Loss scaling |  | reviewed | :/Slide float16 gradients into range by scaling the loss
Activation checkpointing | 69 | reviewed | :/Replay groups of layers to shrink the activation peak
Gradient accumulation | 70 | reviewed | :/Build one optimiser step from several microbatches
Effective batch and contrastive negatives | 79 | reviewed | :/Recover the missing negatives from cached embedding gradients
Attention reads and writes |  | reviewed | :/Count every trip that ordinary attention makes to memory
The matrix that does not fit |  | reviewed | :/Show that the score matrix outgrows every fast memory
Tile attention |  | reviewed | :/Tile the two products of attention and leave the softmax out
The softmax obstacle |  | reviewed | :/Reduce the softmax obstacle to one missing number per tile
Online softmax |  | reviewed | c71ff2b
FlashAttention |  | reviewed | :/Assemble FlashAttention and time one tile against the hardware
FlashAttention backward |  | reviewed | :/Rebuild attention patches in the backward pass from two numbers
FlashAttention-2 |  | reviewed | :/Find the three gaps left after the traffic was gone
FlashAttention-3 |  | reviewed | :/Overlap softmax with products and rotate before rounding to 8 bits
After FlashAttention-3 |  | reviewed | :/Count cycles per unit to compare attention kernels after version 3
Triton |  | reviewed | :/Write a fused softmax and a tiled attention kernel in Triton
torch.compile |  | reviewed | :/Fuse a chain of operations and count the graph breaks
GPU interconnects |  | reviewed | :/Price each path out of a GPU in missed operations
Collective communication |  | reviewed | :/Follow a sum around a ring and split it into two halves
Data parallelism |  | reviewed | :/Average gradients across copies and count tokens per GPU
ZeRO |  | reviewed | :/Put the optimiser between the two halves of an all-reduce
Fully sharded data parallelism |  | reviewed | :/Gather one layer at a time from slices on eight GPUs
Tensor parallelism |  | reviewed | :/Cut an MLP across GPUs so that one sum closes the block
Pipeline parallelism |  | reviewed | :/Count the empty slots in a pipeline of layers
Expert parallelism |  | reviewed | :/Send tokens to the GPUs that hold their experts

## 7. Scale and frontier models

Chapter | Tour | Status | Commit
---|---|---|---
Pretraining data |  | reviewed | :/Follow web text through its filters and find near copies
Kaplan scaling laws |  | reviewed | :/Fit a straight line to loss and predict a model nobody trained
Chinchilla compute allocation |  | reviewed | :/Slide along a fixed budget and find the Chinchilla valley
Scaling after Chinchilla |  | reviewed | :/Count the served tokens and train a smaller model for longer
Model evaluation |  | reviewed | :/Ask how a score was computed and how much of it is luck
Benchmark contamination |  | reviewed | :/Ask whether the model has seen the exam
Emergent abilities debate |  | reviewed | :/Grade one smooth model twice and make a skill appear to jump
Training compute by year |  | reviewed | :/Weigh a training run by its arithmetic in two independent ways
FLOPs per dollar |  | reviewed | :/Turn a training bill into work per dollar and follow the budgets
Power and energy |  | reviewed | :/Turn GPU hours into gigawatt hours and separate power from energy
Algorithmic progress |  | reviewed | :/Shift the loss curve left and call the distance algorithmic progress
What compute jumps enabled |  | reviewed | :/Split a compute jump into chips, time and speed before crediting it
Supervised fine-tuning |  | reviewed | :/Grade the answer tokens and teach a model to reply
LoRA |  | done | :/Show what the rank limit does to the first LoRA step
Reward models |  | reviewed | :/Fit one score per answer from who beat whom
Policy gradients |  | reviewed | :/Push sampled answers by their advantage and climb the average reward
PPO |  | reviewed | :/Reuse a batch of samples and stop when it is used up
RLHF |  | reviewed | :/Chase a learned score on a leash and watch the true score turn
DPO |  | reviewed | :/Read the reward out of the policy and drop the reward model
Constitutional methods |  | reviewed | :/Let a model judge under written rules and cap its confidence
Chain of thought |  | reviewed | :/Give a model scratch paper and count the layers it buys
Self-consistency |  | reviewed | :/Let forty samples vote and see when the crowd is wrong
Verifiers |  | reviewed | :/Pick one right answer out of many and meet the traps
Process rewards |  | reviewed | :/Mark every line of a solution and find the weak step
Search over reasoning |  | reviewed | :/Explore partial solutions and cut the branches that cannot win
RL on verifiable rewards |  | reviewed | :/Reward answers with a program and find the problems that teach
GRPO |  | reviewed | :/Grade each answer against its siblings and drop the critic
Test-time compute |  | reviewed | :/Spend compute on the answer and ask when a bigger model is cheaper
The o1 generation |  | reviewed | :/Separate what was published about o1 from what was guessed
The R1 generation |  | reviewed | :/Read an open reasoning recipe and price it
Reasoning after R1 |  | reviewed | :/Compare later reasoning models by score, effort and tools
KV cache |  | reviewed | :/Keep old keys and values because the past does not change
Prefill and decode |  | reviewed | :/Time one pass against two limits and split serving into two phases
Continuous batching |  | reviewed | :/Swap requests between decoding steps and fill the idle slots
Paged attention |  | reviewed | :/Give the cache out in small blocks and let answers share them
Speculative decoding |  | reviewed | :/Let a small model guess ahead and repair what the target rejects
Long context |  | reviewed | :/Pay for long prompts in memory, squared work and recall
Retrieval-augmented generation |  | drafted | :/Draft the retrieval-augmented generation chapter
Agents and tool use |  | reviewed | :/Put a model in a loop that acts, and count what each step risks
Interpretability |  | reviewed | :/Separate what a network contains from what it uses
The frontier today |  | reviewed | :/Date the frontier and mark what nobody has published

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
