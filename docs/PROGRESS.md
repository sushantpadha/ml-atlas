# Progress

Phase 3 (reprioritised to Part 3: Attention -> Modern LLMs). Next units: tokens, embeddings, attention. (Skipping remaining Part 0, Part 1, and Part 6 GPUs for now; see docs/FEEDBACK.md.)

Gradients passed autograd, central differences, the tangent-step check and visual review. The six-chapter revision commit also passed the full browser and build checks in a fresh clone.

The first revision pass added a prediction and two linked review bullets to each finished chapter. Browser tests cover hidden answers, the reveal and the tour handoff. Keep future revision passes separate.

Matrix multiplication passed the independent math review after clarifying the retrieval directions. PyTorch verified each cell and the effect of moving along each input axis.

Dot products passed angle, distance and ranking checks. The adjustable projection works across all four browser configurations.

The shapes chapter passed numerical, browser and reviewer checks. A clean clone at 64d21f0 also passed npm ci and npm run check with AIML_VENV_PATH set.

The tour introduction uses invented unit vectors. Verified both retrieval directions, the rotation invariant, the soft loss reduction and the first tour handoff. The starter tasks remain unsolved.

Map and reader built. Chrome passed offline reload, chapter note and backup restoration at both widths and in both themes. Passage notes and section progress passed the same round trip with the scaling chapter. Its PyTorch, autograd and reviewer checks passed after aligning the slider with the text.

Phase 1 complete. Validated the graph, tour closure, source IDs and generated table. Added notation, initial readings and design notes. Chapter evidence, timeline dates and browser checks follow in their respective units.

Phase 2 complete. Two full chapters passed technical and teaching reviews with corrections. Verified the map at both zoom densities, read and annotated offline, and restored progress in both themes at 390 and 1440 px. Checked examples and gradients on CPU. No GPU benchmarks ran. Next, write the optional tour in order.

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
The model, loss and optimizer recipe | 13 | planned | -
Linear regression | 15 | planned | -
Ridge regression |  | planned | -
Lasso regression |  | planned | -
Logistic regression | 21 | planned | -
Softmax regression | 22 | planned | -
Discriminative and generative models |  | planned | -
Naive Bayes |  | planned | -
Gaussian discriminant analysis |  | planned | -
SVMs and margins |  | planned | -
Kernels | 23 | planned | -
Kernel regression, Nadaraya-Watson | 24 | planned | -
Nearest neighbours |  | planned | -
Metric learning |  | planned | -
K-means |  | planned | -
Expectation-maximization |  | planned | -
Principal component analysis |  | planned | -
Decision trees |  | planned | -
Boosting |  | planned | -
Train and test error | 43 | planned | -
Bias-variance tradeoff |  | planned | -
Double descent |  | planned | -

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
Tokens | 19 | planned | -
Embeddings | 20 | planned | -
Attention as a soft lookup | 25 | planned | -
Why we divide by the square root of d_h | 26 | done | e754ce5
Multi-head attention | 27 | planned | -
Causal and padding masks | 28 | planned | -
Position information | 29 | planned | -
The transformer MLP | 30 | planned | -
The pre-LN transformer block | 35 | planned | -
Vision Transformer | 36 | planned | -
BERT |  | planned | -
GPT |  | planned | -
Tokenisers |  | planned | -
Byte pair encoding |  | planned | -
Decoding |  | planned | -
Sampling strategies |  | planned | -
RoPE |  | planned | -
RMSNorm |  | planned | -
SwiGLU |  | planned | -
Multi-query attention |  | planned | -
Grouped-query attention |  | planned | -
Multi-head latent attention |  | planned | -
Sliding-window attention |  | planned | -
Sparse attention |  | planned | -
Linear attention |  | planned | -
State space models |  | planned | -
Attention and state space hybrids |  | planned | -
Mixture of experts |  | planned | -

## 4. Contrastive learning

Chapter | Tour | Status | Commit
---|---|---|---
Representation learning | 38 | planned | -
Triplet loss |  | planned | -
InfoNCE | 39 | planned | -
Temperature | 40 | planned | -
SimCLR |  | planned | -
MoCo |  | planned | -
CLIP and its two towers | 41 | planned | -
Zero-shot classification | 42 | planned | -
Top-1 and recall at K | 44 | planned | -
Web pairs and false negatives | 46 | planned | -
SigLIP |  | planned | -
Vision-language models |  | planned | -

## 5. Model compression

Chapter | Tour | Status | Commit
---|---|---|---
Where the parameters go | 49 | planned | -
Soft labels | 52 | planned | -
The squared temperature factor | 55 | planned | -
Distillation families | 53 | planned | -
FitNets and feature matching | 59 | planned | -
Attention transfer |  | planned | -
Relational distillation |  | planned | -
Contrastive representation distillation |  | planned | -
Decoupled distillation |  | planned | -
The DeiT distillation token |  | planned | -
Patient and consistent teachers |  | planned | -
Self-distillation and DINO |  | planned | -
Sequence distillation |  | planned | -
Forward and reverse KL |  | planned | -
On-policy distillation |  | planned | -
Reasoning traces |  | planned | -
Magnitude pruning |  | planned | -
Structured pruning | 50 | planned | -
Learnable masks | 51 | planned | -
Lottery tickets |  | planned | -
Affinity mimicking | 56 | planned | -
Weight inheritance | 57 | planned | -
Progressive compression | 58 | planned | -
Comparing CLIP distillation methods | 60 | planned | -
MobileCLIP |  | planned | -
Number formats |  | planned | -
Post-training quantisation |  | planned | -
Quantisation-aware training |  | planned | -
LoRA |  | planned | -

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
FlashAttention |  | drafted | :/Assemble FlashAttention and time one tile against the hardware
FlashAttention backward |  | drafted | :/Rebuild attention patches in the backward pass from two numbers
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
Pretraining data |  | planned | -
Kaplan scaling laws |  | planned | -
Chinchilla compute allocation |  | planned | -
Scaling after Chinchilla |  | planned | -
Emergent abilities debate |  | planned | -
Training compute by year |  | planned | -
FLOPs per dollar |  | planned | -
Power and energy |  | planned | -
Algorithmic progress |  | planned | -
What compute jumps enabled |  | planned | -
Supervised fine-tuning |  | planned | -
Reward models |  | planned | -
Policy gradients |  | planned | -
PPO |  | planned | -
RLHF |  | planned | -
DPO |  | planned | -
Constitutional methods |  | planned | -
Chain of thought |  | planned | -
Self-consistency |  | planned | -
Verifiers |  | planned | -
Process rewards |  | planned | -
Search over reasoning |  | planned | -
RL on verifiable rewards |  | planned | -
GRPO |  | planned | -
Test-time compute |  | planned | -
The o1 generation |  | planned | -
The R1 generation |  | planned | -
Reasoning after R1 |  | planned | -
KV cache |  | planned | -
Prefill and decode |  | planned | -
Continuous batching |  | planned | -
Paged attention |  | planned | -
Speculative decoding |  | planned | -
Long context |  | planned | -
Agents and tool use |  | planned | -
Model evaluation |  | planned | -
Benchmark contamination |  | planned | -
Interpretability |  | planned | -
The frontier today |  | planned | -

## 8. TinyCLIP

Chapter | Tour | Status | Commit
---|---|---|---
A tour of TinyCLIP | 1 | done | 64d21f0
Read the TinyCLIP paper | 61 | planned | -
Trace the official code | 62 | planned | -
A0. Attention and a ViT block | 37 | planned | -
A1. Zero-shot CIFAR | 45 | planned | -
Data. COCO and Flickr30k | 47 | planned | -
Plan a small experiment | 80 | planned | -
Read the results | 81 | planned | -
