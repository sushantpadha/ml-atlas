# Chapter tracker

Snapshot from the current chapter ledger and source packs. Pending chapters have no integrated draft. Drafted chapters await review. Preparation tracks work for the expanded survey chapters, so a chapter can be done in its first form and have a new source pack.

| Scope | Pending | Drafted | Reviewed | Done |
| --- | ---: | ---: | ---: | ---: |
| TinyCLIP and Attention to Modern LLMs | 26 | 58 | 0 | 39 |
| Other chapters | 33 | 51 | 0 | 30 |
| Whole atlas | 59 | 109 | 0 | 69 |

The two priority paths share 9 chapters. Each chapter appears once. The two survey pilots are in separate worktrees while they are checked. Wider drafting waits for pilot feedback.

## TinyCLIP and Attention to Modern LLMs

Pending chapters come first. Within each group, the order follows the TinyCLIP tour, then the remaining Attention to Modern LLMs chapters.

### Pending chapters

| Chapter | Status | Preparation |
| --- | --- | --- |
| Random variables (`random-variables`) | Pending | - |
| Expectation (`expectation`) | Pending | - |
| Sampling (`sampling`) | Pending | - |
| Gradient descent and SGD (`sgd`) | Pending | Pilot style pass complete, Source pack ready |
| Entropy (`entropy`) | Pending | - |
| Cross-entropy (`cross-entropy`) | Pending | Pilot in finishing, Source pack ready |
| Maximum likelihood (`mle`) | Pending | Framed |
| Variance (`variance`) | Pending | - |
| MLPs as learned features (`mlp`) | Pending | - |
| Activations and saturation (`activations`) | Pending | - |
| Initialisation and variance (`initialisation`) | Pending | Pack in review |
| Chain rule and Jacobian-vector products (`chain`) | Pending | - |
| Backprop and autodiff (`backprop`) | Pending | Source pack ready |
| Residual connections (`residual`) | Pending | - |
| Layer norm (`layernorm`) | Pending | - |
| Monte Carlo estimates (`monte-carlo`) | Pending | - |
| KL divergence (`kl`) | Pending | - |
| Throughput and latency (`throughput`) | Pending | - |
| CPU and GPU (`cpu-gpu`) | Pending | - |
| SIMT execution (`simt`) | Pending | - |
| Warps and SMs (`warps`) | Pending | - |
| Momentum (`momentum`) | Pending | - |
| Adam (`adam`) | Pending | Source pack ready |
| AdamW (`adamw`) | Pending | - |
| Learning rate warmup (`warmup`) | Pending | - |
| Learning rate decay (`decay`) | Pending | - |

### Chapters with drafts

| Chapter | Status | Preparation |
| --- | --- | --- |
| A tour of TinyCLIP (`tour`) | Done | - |
| Shapes, batching and broadcasting (`shapes`) | Done | - |
| Vectors and dot products as similarity (`dot`) | Done | - |
| Matrices as maps and matmul as many dot products (`matmul`) | Done | - |
| Gradients (`gradients`) | Done | Source pack ready |
| The model, loss and optimizer recipe (`recipe`) | Drafted | - |
| Linear regression (`linear`) | Drafted | Source pack ready |
| Tokens (`tokens`) | Drafted | - |
| Embeddings (`embeddings`) | Drafted | Framed |
| Logistic regression (`logistic`) | Drafted | Source pack ready |
| Softmax regression (`softmax`) | Drafted | Source pack ready |
| Kernels (`kernels`) | Done | Source pack ready |
| Kernel regression, Nadaraya-Watson (`kernel-regression`) | Drafted | - |
| Attention as a soft lookup (`attention`) | Done | Pilot source notes |
| Why we divide by the square root of d_h (`scaling`) | Done | - |
| Multi-head attention (`heads`) | Drafted | - |
| Causal and padding masks (`masks`) | Drafted | - |
| Position information (`positions`) | Drafted | Source pack ready |
| The transformer MLP (`transformer-mlp`) | Drafted | - |
| The pre-LN transformer block (`block`) | Drafted | Source pack ready |
| Vision Transformer (`vit`) | Drafted | Source pack ready |
| A0. Attention and a ViT block (`a0`) | Done | - |
| Representation learning (`representation`) | Done | Framed |
| InfoNCE (`infonce`) | Done | Pilot source notes |
| Temperature (`temperature`) | Done | Framed |
| CLIP and its two towers (`clip`) | Done | Source pack ready |
| Zero-shot classification (`zero-shot`) | Done | - |
| Train and test error (`generalisation`) | Drafted | Source pack ready |
| Top-1 and recall at K (`metrics`) | Done | - |
| A1. Zero-shot CIFAR (`a1`) | Done | - |
| Web pairs and false negatives (`noise`) | Done | - |
| Data. COCO and Flickr30k (`data`) | Done | - |
| Where the parameters go (`redundancy`) | Done | - |
| Structured pruning (`structured`) | Done | Source pack ready |
| Learnable masks (`learned-masks`) | Done | - |
| Soft labels (`soft-labels`) | Done | Source pack ready |
| Distillation families (`families`) | Done | - |
| The squared temperature factor (`t-squared`) | Done | - |
| Affinity mimicking (`affinity`) | Done | Source pack ready |
| Weight inheritance (`inheritance`) | Done | - |
| Progressive compression (`stages`) | Done | - |
| FitNets and feature matching (`fitnets`) | Done | Framed |
| Comparing CLIP distillation methods (`clip-kd`) | Done | - |
| Read the TinyCLIP paper (`paper`) | Done | - |
| Trace the official code (`repository`) | Done | - |
| The GPU memory hierarchy (`memory`) | Drafted | - |
| Mixed precision (`precision`) | Drafted | - |
| Activation checkpointing (`checkpointing`) | Drafted | - |
| Gradient accumulation (`accumulation`) | Drafted | - |
| Bandwidth in numbers (`bandwidth`) | Drafted | - |
| Arithmetic intensity (`arithmetic-intensity`) | Drafted | - |
| The roofline model (`roofline`) | Drafted | Framed |
| Effective batch and contrastive negatives (`effective-batch`) | Drafted | - |
| Plan a small experiment (`experiment`) | Done | - |
| Read the results (`results`) | Done | - |
| GPT (`gpt`) | Drafted | Source pack ready |
| Tokenisers (`tokenisers`) | Drafted | - |
| Byte pair encoding (`bpe`) | Drafted | - |
| Decoding (`decoding`) | Drafted | Framed |
| Sampling strategies (`decoder-sampling`) | Drafted | - |
| RoPE (`rope`) | Done | - |
| RMSNorm (`rmsnorm`) | Drafted | - |
| SwiGLU (`swiglu`) | Drafted | - |
| KV cache (`kv-cache`) | Drafted | Framed |
| Multi-query attention (`mqa`) | Drafted | - |
| Grouped-query attention (`gqa`) | Drafted | - |
| Multi-head latent attention (`mla`) | Done | - |
| Mixture of experts (`moe`) | Drafted | Framed |
| Pretraining data (`pretraining-data`) | Drafted | - |
| Kaplan scaling laws (`kaplan-scaling`) | Drafted | - |
| Chinchilla compute allocation (`chinchilla`) | Drafted | Framed |
| Scaling after Chinchilla (`scaling-after-chinchilla`) | Drafted | - |
| Supervised fine-tuning (`sft`) | Drafted | - |
| Reward models (`reward-models`) | Drafted | - |
| Policy gradients (`policy-gradients`) | Done | Framed |
| PPO (`ppo`) | Done | - |
| RLHF (`rlhf`) | Drafted | Framed |
| DPO (`dpo`) | Done | - |
| Chain of thought (`chain-of-thought`) | Drafted | - |
| Self-consistency (`self-consistency`) | Drafted | - |
| Verifiers (`verifiers`) | Drafted | - |
| Process rewards (`process-rewards`) | Drafted | - |
| Search over reasoning (`search`) | Drafted | - |
| Test-time compute (`test-time-compute`) | Drafted | Framed |
| RL on verifiable rewards (`rlvr`) | Drafted | - |
| GRPO (`grpo`) | Done | Framed |
| The o1 generation (`o1-generation`) | Drafted | - |
| The R1 generation (`r1-generation`) | Drafted | - |
| Reasoning after R1 (`reasoning-after-r1`) | Drafted | - |
| Prefill and decode (`prefill-decode`) | Drafted | - |
| Continuous batching (`continuous-batching`) | Drafted | - |
| Paged attention (`paged-attention`) | Drafted | - |
| Speculative decoding (`speculative-decoding`) | Drafted | - |
| Long context (`long-context`) | Drafted | - |
| Agents and tool use (`agents-tools`) | Drafted | - |
| Model evaluation (`evaluation`) | Drafted | - |
| The frontier today (`frontier-today`) | Drafted | - |

## Other chapters

### Mathematics

| Chapter | Status | Preparation |
| --- | --- | --- |
| Projections (`projections`) | Pending | - |
| Least squares (`least-squares`) | Pending | - |
| Eigenvectors (`eigenvectors`) | Pending | - |
| Singular value decomposition (`svd`) | Pending | - |
| Low-rank approximation (`low-rank`) | Pending | - |
| Curvature and conditioning (`curvature`) | Pending | - |
| Gaussians (`gaussians`) | Pending | - |
| Bayes' rule (`bayes`) | Pending | - |
| Priors and MAP (`priors-map`) | Pending | - |
| Statistical bias and variance (`statistical-bias-variance`) | Pending | - |

### Classical ML

| Chapter | Status | Preparation |
| --- | --- | --- |
| Ridge regression (`ridge`) | Drafted | - |
| Lasso regression (`lasso`) | Drafted | - |
| Discriminative and generative models (`discriminative-generative`) | Drafted | - |
| Naive Bayes (`naive-bayes`) | Drafted | - |
| Gaussian discriminant analysis (`gda`) | Drafted | - |
| SVMs and margins (`svm`) | Done | - |
| Kernel approximation (`kernel-approximation`) | Done | - |
| Neural tangent kernels (`ntk`) | Done | - |
| Nearest neighbours (`nearest-neighbours`) | Drafted | - |
| Metric learning (`metric-learning`) | Drafted | - |
| K-means (`k-means`) | Drafted | - |
| Expectation-maximization (`em`) | Drafted | - |
| Principal component analysis (`pca`) | Drafted | - |
| Decision trees (`trees`) | Drafted | - |
| Boosting (`boosting`) | Drafted | - |
| Bias-variance tradeoff (`bias-variance-tradeoff`) | Drafted | - |
| Double descent (`double-descent`) | Drafted | - |

### Deep networks

| Chapter | Status | Preparation |
| --- | --- | --- |
| Convolution (`convolution`) | Pending | - |
| LeNet (`lenet`) | Pending | - |
| AlexNet and the 2012 shift (`alexnet`) | Pending | - |
| VGG (`vgg`) | Pending | - |
| Inception (`inception`) | Pending | - |
| Batch norm (`batchnorm`) | Pending | Framed |
| Regularisation (`regularisation`) | Pending | - |
| Data augmentation (`augmentation`) | Pending | - |
| Word2vec (`word2vec`) | Pending | - |
| RNNs (`rnn`) | Pending | - |
| LSTMs (`lstm`) | Pending | - |
| Sequence to sequence models (`seq2seq`) | Pending | - |
| Bahdanau attention (`bahdanau-attention`) | Pending | - |
| Autoencoders (`autoencoders`) | Pending | - |
| VAEs (`vae`) | Pending | - |
| GANs (`gan`) | Pending | - |
| Diffusion models (`diffusion`) | Pending | - |

### Attention and transformers

| Chapter | Status | Preparation |
| --- | --- | --- |
| BERT (`bert`) | Drafted | - |
| Sliding-window attention (`sliding-window`) | Drafted | - |
| Sparse attention (`sparse-attention`) | Drafted | - |
| Linear attention (`linear-attention`) | Done | Framed |
| State space models (`state-space-models`) | Drafted | - |
| Attention and state space hybrids (`hybrids`) | Drafted | - |

### Contrastive learning

| Chapter | Status | Preparation |
| --- | --- | --- |
| Triplet loss (`triplet`) | Done | - |
| SimCLR (`simclr`) | Done | - |
| MoCo (`moco`) | Done | - |
| SigLIP (`siglip`) | Done | - |
| Vision-language models (`vlm`) | Done | - |

### Model compression

| Chapter | Status | Preparation |
| --- | --- | --- |
| Attention transfer (`transfer`) | Done | - |
| Relational distillation (`relational`) | Done | - |
| Contrastive representation distillation (`crd`) | Done | - |
| Decoupled distillation (`decoupled`) | Done | - |
| The DeiT distillation token (`deit`) | Done | - |
| Patient and consistent teachers (`patient`) | Done | - |
| Self-distillation and DINO (`dino`) | Done | - |
| Sequence distillation (`sequence-kd`) | Done | - |
| Forward and reverse KL (`reverse-kl`) | Done | - |
| On-policy distillation (`on-policy`) | Done | - |
| Reasoning traces (`traces`) | Done | - |
| Magnitude pruning (`magnitude`) | Done | - |
| Lottery tickets (`lottery`) | Done | - |
| MobileCLIP (`mobileclip`) | Done | - |
| Number formats (`formats`) | Done | - |
| Post-training quantisation (`ptq`) | Done | - |
| Quantisation-aware training (`qat`) | Done | - |
| LoRA (`lora`) | Done | - |

### GPUs and memory

| Chapter | Status | Preparation |
| --- | --- | --- |
| CUDA kernels (`cuda-kernel`) | Pending | - |
| CUDA blocks and grids (`cuda-blocks`) | Pending | - |
| Shared memory (`shared-memory`) | Pending | - |
| GPU synchronisation (`synchronisation`) | Pending | - |
| Occupancy (`occupancy`) | Drafted | - |
| Coalesced access (`coalescing`) | Drafted | - |
| Naive matmul (`naive-matmul`) | Pending | - |
| Matmul tiled for caches (`cache-tiled-matmul`) | Pending | - |
| Matmul tiled for GPUs (`gpu-tiled-matmul`) | Drafted | Framed |
| Tensor cores (`tensor-cores`) | Drafted | - |
| Loss scaling (`loss-scaling`) | Drafted | - |
| Attention reads and writes (`attention-io`) | Drafted | - |
| The matrix that does not fit (`attention-matrix`) | Drafted | - |
| Tile attention (`attention-tiling`) | Drafted | - |
| The softmax obstacle (`softmax-tiling-problem`) | Drafted | - |
| Online softmax (`online-softmax`) | Done | - |
| FlashAttention (`flashattention`) | Done | Framed |
| FlashAttention backward (`flashattention-backward`) | Done | - |
| FlashAttention-2 (`flashattention-2`) | Drafted | - |
| FlashAttention-3 (`flashattention-3`) | Drafted | - |
| After FlashAttention-3 (`flashattention-later`) | Drafted | - |
| Triton (`triton`) | Drafted | - |
| torch.compile (`torch-compile`) | Drafted | - |
| Profiling GPU work (`profiling`) | Drafted | - |
| GPU interconnects (`interconnects`) | Drafted | - |
| Collective communication (`collectives`) | Drafted | - |
| Data parallelism (`data-parallel`) | Drafted | - |
| Tensor parallelism (`tensor-parallel`) | Drafted | - |
| Pipeline parallelism (`pipeline-parallel`) | Drafted | - |
| Expert parallelism (`expert-parallel`) | Drafted | - |
| ZeRO (`zero`) | Drafted | Framed |
| Fully sharded data parallelism (`fsdp`) | Drafted | - |

### Scale and frontier models

| Chapter | Status | Preparation |
| --- | --- | --- |
| Emergent abilities debate (`emergence`) | Drafted | - |
| Training compute by year (`training-compute`) | Drafted | Framed |
| FLOPs per dollar (`flops-dollar`) | Drafted | - |
| Power and energy (`power`) | Drafted | - |
| Algorithmic progress (`algorithmic-progress`) | Drafted | - |
| What compute jumps enabled (`compute-milestones`) | Drafted | - |
| Constitutional methods (`constitutional`) | Drafted | - |
| Benchmark contamination (`contamination`) | Drafted | - |
| Interpretability (`interpretability`) | Drafted | - |

Status comes from [status.json](status.json). Chapter scope and source preparation follow the [spine](SPINE.md).
