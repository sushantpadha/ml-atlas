# Progress

1. **Review.** Take the `drafted` chapters through the [review brief](briefs/review.md), from Part 7 down to Part 1.
2. **Strict review.** Work through [issue #9](https://github.com/sushantpadha/ml-atlas/issues/9) in the same order.
3. **TinyCLIP prerequisites, alongside.** Write the `planned` chapters that have a tour number, from their packs or [plans](../book/chapter-plans/). Then expand the short pages for gradients, linear regression, logistic regression, generalisation and position information into the surveys their packs plan.
4. **On request.** Other planned chapters, and the [practice brief](briefs/practice.md).

The table below comes from the [chapter-plans](../book/chapter-plans/). Run `npm run progress` after changing a status.

<!-- generated -->

## 0. Mathematics

Chapter | Tour | Status
---|---|---
Shapes, batching and broadcasting | 2 | reviewed
Vectors and dot products as similarity | 3 | reviewed
Matrices as maps and matmul as many dot products | 4 | reviewed
Projections |  | planned
Least squares |  | planned
Eigenvectors |  | planned
Singular value decomposition |  | planned
Low-rank approximation |  | planned
Gradients | 5 | reviewed
Chain rule and Jacobian-vector products | 31 | reviewed
Curvature and conditioning |  | planned
Random variables | 6 | reviewed
Expectation | 7 | reviewed
Variance | 14 | reviewed
Gaussians |  | planned
Bayes' rule |  | planned
Sampling | 8 | reviewed
Monte Carlo estimates | 48 | reviewed
Entropy | 10 | reviewed
Cross-entropy | 11 | reviewed
KL divergence | 54 | reviewed
Maximum likelihood | 12 | reviewed
Priors and MAP |  | planned
Statistical bias and variance |  | planned
Gradient descent and SGD | 9 | reviewed
Momentum | 74 | reviewed
Adam | 75 | reviewed
AdamW | 76 | reviewed
Learning rate warmup | 77 | reviewed
Learning rate decay | 78 | reviewed

## 1. Classical ML

Chapter | Tour | Status
---|---|---
The model, loss and optimizer recipe | 13 | reviewed
Linear regression | 15 | reviewed
Ridge regression |  | reviewed
Lasso regression |  | reviewed
Logistic regression | 21 | reviewed
Softmax regression | 22 | reviewed
Discriminative and generative models |  | reviewed
Naive Bayes |  | reviewed
Gaussian discriminant analysis |  | reviewed
SVMs and margins |  | reviewed
Kernels | 23 | done
Kernel approximation |  | done
Neural tangent kernels |  | done
Kernel regression, Nadaraya-Watson | 24 | reviewed
Nearest neighbours |  | reviewed
Metric learning |  | reviewed
K-means |  | reviewed
Expectation-maximization |  | reviewed
Principal component analysis |  | reviewed
Decision trees |  | reviewed
Boosting |  | reviewed
Train and test error | 43 | reviewed
Bias-variance tradeoff |  | reviewed
Double descent |  | reviewed

## 2. Deep networks

Chapter | Tour | Status
---|---|---
MLPs as learned features | 16 | reviewed
Backprop and autodiff | 32 | reviewed
Activations and saturation | 17 | reviewed
Initialisation and variance | 18 | reviewed
Convolution |  | planned
LeNet |  | planned
AlexNet and the 2012 shift |  | planned
VGG |  | planned
Inception |  | planned
Residual connections | 33 | reviewed
Batch norm |  | planned
Layer norm | 34 | reviewed
Regularisation |  | planned
Data augmentation |  | planned
Word2vec |  | planned
RNNs |  | planned
LSTMs |  | planned
Sequence to sequence models |  | planned
Bahdanau attention |  | planned
Autoencoders |  | planned
VAEs |  | planned
GANs |  | planned
Diffusion models |  | planned

## 3. Attention and transformers

Chapter | Tour | Status
---|---|---
Tokens | 19 | reviewed
Embeddings | 20 | reviewed
Attention as a soft lookup | 25 | reviewed
Why we divide by the square root of d_h | 26 | reviewed
Multi-head attention | 27 | reviewed
Causal and padding masks | 28 | reviewed
Position information | 29 | reviewed
The transformer MLP | 30 | reviewed
The pre-LN transformer block | 35 | reviewed
Vision Transformer | 36 | reviewed
BERT |  | reviewed
GPT |  | reviewed
Tokenisers |  | reviewed
Byte pair encoding |  | reviewed
Decoding |  | reviewed
Sampling strategies |  | reviewed
RoPE |  | reviewed
RMSNorm |  | reviewed
SwiGLU |  | reviewed
Multi-query attention |  | reviewed
Grouped-query attention |  | reviewed
Multi-head latent attention |  | reviewed
Sliding-window attention |  | reviewed
Sparse attention |  | reviewed
Linear attention |  | reviewed
State space models |  | reviewed
Attention and state space hybrids |  | reviewed
Mixture of experts |  | reviewed

## 4. Contrastive and multimodal learning

Chapter | Tour | Status
---|---|---
Representation learning | 38 | reviewed
Triplet loss |  | reviewed
InfoNCE | 39 | done
Temperature | 40 | reviewed
What does the InfoNCE bound measure? |  | reviewed
SimCLR |  | reviewed
MoCo |  | reviewed
Self-distillation and DINO |  | reviewed
Masked image modelling |  | reviewed
CLIP and its two towers | 41 | reviewed
Zero-shot classification | 42 | reviewed
Top-1 and recall at K | 44 | reviewed
Web pairs and false negatives | 46 | reviewed
SigLIP |  | reviewed
Vision-language models |  | reviewed

## 5. Model compression

Chapter | Tour | Status
---|---|---
Where the parameters go | 49 | reviewed
Magnitude pruning |  | reviewed
Lottery tickets |  | reviewed
Structured pruning | 50 | reviewed
Learnable masks | 51 | reviewed
Factoring a deployed layer |  | reviewed
Soft labels | 52 | reviewed
The squared temperature factor | 55 | reviewed
Distillation families | 53 | reviewed
FitNets and feature matching | 59 | reviewed
Attention transfer |  | reviewed
Relational distillation |  | reviewed
Contrastive representation distillation |  | reviewed
Decoupled distillation |  | reviewed
The DeiT distillation token |  | reviewed
Patient and consistent teachers |  | reviewed
Sequence distillation |  | reviewed
Forward and reverse KL |  | reviewed
On-policy distillation |  | reviewed
Reasoning traces |  | reviewed
Affinity mimicking | 56 | reviewed
Weight inheritance | 57 | reviewed
Progressive compression | 58 | reviewed
Comparing CLIP distillation methods | 60 | reviewed
MobileCLIP |  | reviewed
Number formats |  | reviewed
Post-training quantisation |  | reviewed
Quantisation-aware training |  | reviewed

## 6. GPUs and memory

Chapter | Tour | Status
---|---|---
Throughput and latency | 63 | reviewed
CPU and GPU | 64 | reviewed
SIMT execution | 65 | reviewed
Warps and SMs | 66 | reviewed
The GPU memory hierarchy | 67 | reviewed
Bandwidth in numbers | 71 | reviewed
Arithmetic intensity | 72 | reviewed
The roofline model | 73 | reviewed
CUDA kernels |  | reviewed
Profiling GPU work |  | reviewed
CUDA blocks and grids |  | reviewed
Shared memory |  | reviewed
GPU synchronisation |  | reviewed
Occupancy |  | reviewed
Coalesced access |  | reviewed
Naive matmul |  | reviewed
Matmul tiled for caches |  | reviewed
Matmul tiled for GPUs |  | reviewed
Tensor cores |  | reviewed
Mixed precision | 68 | reviewed
Loss scaling |  | reviewed
Activation checkpointing | 69 | reviewed
Gradient accumulation | 70 | reviewed
Effective batch and contrastive negatives | 79 | reviewed
Attention reads and writes |  | reviewed
The matrix that does not fit |  | reviewed
Tile attention |  | reviewed
The softmax obstacle |  | reviewed
Online softmax |  | reviewed
FlashAttention |  | reviewed
FlashAttention backward |  | reviewed
FlashAttention-2 |  | reviewed
FlashAttention-3 |  | reviewed
After FlashAttention-3 |  | reviewed
Triton |  | reviewed
torch.compile |  | reviewed
GPU interconnects |  | reviewed
Collective communication |  | reviewed
Data parallelism |  | reviewed
ZeRO |  | reviewed
Fully sharded data parallelism |  | reviewed
Tensor parallelism |  | reviewed
Pipeline parallelism |  | reviewed
Expert parallelism |  | reviewed

## 7. Scale and frontier models

Chapter | Tour | Status
---|---|---
Pretraining data |  | reviewed
Kaplan scaling laws |  | reviewed
Chinchilla compute allocation |  | reviewed
Scaling after Chinchilla |  | reviewed
Model evaluation |  | reviewed
Benchmark contamination |  | reviewed
Emergent abilities debate |  | reviewed
Training compute by year |  | reviewed
FLOPs per dollar |  | reviewed
Power and energy |  | reviewed
Algorithmic progress |  | reviewed
What compute jumps enabled |  | reviewed
Supervised fine-tuning |  | reviewed
LoRA |  | done
Reward models |  | reviewed
Policy gradients |  | reviewed
PPO |  | reviewed
RLHF |  | reviewed
DPO |  | reviewed
Constitutional methods |  | reviewed
Chain of thought |  | reviewed
Self-consistency |  | reviewed
Verifiers |  | reviewed
Process rewards |  | reviewed
Search over reasoning |  | reviewed
RL on verifiable rewards |  | reviewed
GRPO |  | reviewed
Test-time compute |  | reviewed
The o1 generation |  | reviewed
The R1 generation |  | reviewed
Reasoning after R1 |  | reviewed
KV cache |  | reviewed
Prefill and decode |  | reviewed
Continuous batching |  | reviewed
Paged attention |  | reviewed
Speculative decoding |  | reviewed
Long context |  | reviewed
Retrieval-augmented generation |  | reviewed
Agents and tool use |  | reviewed
Interpretability |  | reviewed
The frontier today |  | reviewed

## 8. TinyCLIP

Chapter | Tour | Status
---|---|---
A tour of TinyCLIP | 1 | done
Read the TinyCLIP paper | 61 | done
Trace the official code | 62 | done
A0. Attention and a ViT block | 37 | done
A1. Zero-shot CIFAR | 45 | done
Data. COCO and Flickr30k | 47 | done
Plan a small experiment | 80 | done
Read the results | 81 | done
