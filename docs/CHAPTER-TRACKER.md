# Chapter tracker

Snapshot from the current chapter ledger and source packs. Pending chapters have no integrated draft. Drafted chapters await review. Preparation tracks work for the expanded survey chapters, so a chapter can be done in its first form and have a new source pack.

| Scope | Pending | Drafted | Reviewed | Done |
| --- | ---: | ---: | ---: | ---: |
| TinyCLIP and Attention to Modern LLMs | 24 | 60 | 0 | 39 |
| Other chapters | 33 | 51 | 0 | 30 |
| Whole atlas | 57 | 111 | 0 | 69 |

The two priority paths share 9 chapters. Each chapter appears once. The cross-entropy and SGD survey pilots are on main. The next survey drafts use cross-entropy and SVM as voice examples.

## TinyCLIP and Attention to Modern LLMs

Pending chapters come first. Within each group, the order follows the TinyCLIP tour, then the remaining Attention to Modern LLMs chapters.

### Pending chapters

| Chapter | Status | Survey form | Preparation |
| --- | --- | --- | --- |
| Random variables (`random-variables`) | Pending | - | Source pack ready |
| Expectation (`expectation`) | Pending | - | Source pack ready |
| Sampling (`sampling`) | Pending | - | Source pack ready |
| Entropy (`entropy`) | Pending | - | Source pack ready |
| Maximum likelihood (`mle`) | Pending | - | Source pack ready |
| Variance (`variance`) | Pending | - | Source pack ready |
| MLPs as learned features (`mlp`) | Pending | - | - |
| Activations and saturation (`activations`) | Pending | - | Covered in the `initialisation` frame |
| Initialisation and variance (`initialisation`) | Pending | - | Source pack ready |
| Chain rule and Jacobian-vector products (`chain`) | Pending | - | Covered in the `backprop` frame |
| Backprop and autodiff (`backprop`) | Pending | - | Source pack ready |
| Residual connections (`residual`) | Pending | - | Covered in the `initialisation` frame |
| Layer norm (`layernorm`) | Pending | - | Ready in the `batchnorm` source pack |
| Monte Carlo estimates (`monte-carlo`) | Pending | - | Source pack ready |
| KL divergence (`kl`) | Pending | - | Covered in the `cross-entropy` frame |
| Throughput and latency (`throughput`) | Pending | - | Ready in the `roofline` source pack |
| CPU and GPU (`cpu-gpu`) | Pending | - | Ready in the `roofline` source pack |
| SIMT execution (`simt`) | Pending | - | Ready in the `roofline` source pack |
| Warps and SMs (`warps`) | Pending | - | Ready in the `roofline` source pack |
| Momentum (`momentum`) | Pending | - | Covered in the `sgd` frame |
| Adam (`adam`) | Pending | - | Source pack ready |
| AdamW (`adamw`) | Pending | - | Covered in the `adam` frame |
| Learning rate warmup (`warmup`) | Pending | - | Covered in the `adam` frame |
| Learning rate decay (`decay`) | Pending | - | Covered in the `sgd` frame |

### Chapters with drafts

| Chapter | Status | Survey form | Preparation |
| --- | --- | --- | --- |
| Gradient descent and SGD (`sgd`) | Drafted | Yes | Source pack ready |
| Cross-entropy (`cross-entropy`) | Drafted | Yes | Source pack ready |
| A tour of TinyCLIP (`tour`) | Done | - | - |
| Shapes, batching and broadcasting (`shapes`) | Done | - | - |
| Vectors and dot products as similarity (`dot`) | Done | - | - |
| Matrices as maps and matmul as many dot products (`matmul`) | Done | - | - |
| Gradients (`gradients`) | Done | - | Source pack ready |
| The model, loss and optimizer recipe (`recipe`) | Drafted | - | - |
| Linear regression (`linear`) | Drafted | - | Source pack ready |
| Tokens (`tokens`) | Drafted | - | - |
| Embeddings (`embeddings`) | Drafted | - | Framed |
| Logistic regression (`logistic`) | Drafted | - | Source pack ready |
| Softmax regression (`softmax`) | Drafted | - | Survey checks passed in worktree, batch integration pending |
| Kernels (`kernels`) | Done | Yes | Source pack ready |
| Kernel regression, Nadaraya-Watson (`kernel-regression`) | Drafted | - | - |
| Attention as a soft lookup (`attention`) | Done | Yes | Pilot source notes |
| Why we divide by the square root of d_h (`scaling`) | Done | - | - |
| Multi-head attention (`heads`) | Drafted | - | - |
| Causal and padding masks (`masks`) | Drafted | - | - |
| Position information (`positions`) | Drafted | - | Source pack ready |
| The transformer MLP (`transformer-mlp`) | Drafted | - | - |
| The pre-LN transformer block (`block`) | Drafted | - | Survey draft committed in worktree, chapter check passed, batch checks pending |
| Vision Transformer (`vit`) | Drafted | - | Source pack ready |
| A0. Attention and a ViT block (`a0`) | Done | - | - |
| Representation learning (`representation`) | Done | - | Framed |
| InfoNCE (`infonce`) | Done | Yes | Pilot source notes |
| Temperature (`temperature`) | Done | - | Framed |
| CLIP and its two towers (`clip`) | Done | - | Survey draft saved in worktree, checks pending, source pack ready |
| Zero-shot classification (`zero-shot`) | Done | - | - |
| Train and test error (`generalisation`) | Drafted | - | Source pack ready |
| Top-1 and recall at K (`metrics`) | Done | - | - |
| A1. Zero-shot CIFAR (`a1`) | Done | - | - |
| Web pairs and false negatives (`noise`) | Done | - | - |
| Data. COCO and Flickr30k (`data`) | Done | - | - |
| Where the parameters go (`redundancy`) | Done | - | - |
| Structured pruning (`structured`) | Done | - | Source pack ready |
| Learnable masks (`learned-masks`) | Done | - | - |
| Soft labels (`soft-labels`) | Done | - | Source pack ready |
| Distillation families (`families`) | Done | - | - |
| The squared temperature factor (`t-squared`) | Done | - | - |
| Affinity mimicking (`affinity`) | Done | - | Source pack ready |
| Weight inheritance (`inheritance`) | Done | - | - |
| Progressive compression (`stages`) | Done | - | - |
| FitNets and feature matching (`fitnets`) | Done | - | Framed |
| Comparing CLIP distillation methods (`clip-kd`) | Done | - | - |
| Read the TinyCLIP paper (`paper`) | Done | - | - |
| Trace the official code (`repository`) | Done | - | - |
| The GPU memory hierarchy (`memory`) | Drafted | - | - |
| Mixed precision (`precision`) | Drafted | - | - |
| Activation checkpointing (`checkpointing`) | Drafted | - | - |
| Gradient accumulation (`accumulation`) | Drafted | - | - |
| Bandwidth in numbers (`bandwidth`) | Drafted | - | - |
| Arithmetic intensity (`arithmetic-intensity`) | Drafted | - | - |
| The roofline model (`roofline`) | Drafted | - | Source pack covers TinyCLIP prerequisites |
| Effective batch and contrastive negatives (`effective-batch`) | Drafted | - | - |
| Plan a small experiment (`experiment`) | Done | - | - |
| Read the results (`results`) | Done | - | - |
| GPT (`gpt`) | Drafted | - | Survey draft saved in worktree, checks pending, source pack ready |
| Tokenisers (`tokenisers`) | Drafted | - | - |
| Byte pair encoding (`bpe`) | Drafted | - | - |
| Decoding (`decoding`) | Drafted | - | Framed |
| Sampling strategies (`decoder-sampling`) | Drafted | - | - |
| RoPE (`rope`) | Done | - | - |
| RMSNorm (`rmsnorm`) | Drafted | - | - |
| SwiGLU (`swiglu`) | Drafted | - | - |
| KV cache (`kv-cache`) | Drafted | - | Framed |
| Multi-query attention (`mqa`) | Drafted | - | - |
| Grouped-query attention (`gqa`) | Drafted | - | - |
| Multi-head latent attention (`mla`) | Done | - | - |
| Mixture of experts (`moe`) | Drafted | - | Framed |
| Pretraining data (`pretraining-data`) | Drafted | - | - |
| Kaplan scaling laws (`kaplan-scaling`) | Drafted | - | - |
| Chinchilla compute allocation (`chinchilla`) | Drafted | - | Framed |
| Scaling after Chinchilla (`scaling-after-chinchilla`) | Drafted | - | - |
| Supervised fine-tuning (`sft`) | Drafted | - | - |
| Reward models (`reward-models`) | Drafted | - | - |
| Policy gradients (`policy-gradients`) | Done | - | Framed |
| PPO (`ppo`) | Done | - | - |
| RLHF (`rlhf`) | Drafted | - | Framed |
| DPO (`dpo`) | Done | - | - |
| Chain of thought (`chain-of-thought`) | Drafted | - | - |
| Self-consistency (`self-consistency`) | Drafted | - | - |
| Verifiers (`verifiers`) | Drafted | - | - |
| Process rewards (`process-rewards`) | Drafted | - | - |
| Search over reasoning (`search`) | Drafted | - | - |
| Test-time compute (`test-time-compute`) | Drafted | - | Framed |
| RL on verifiable rewards (`rlvr`) | Drafted | - | - |
| GRPO (`grpo`) | Done | - | Framed |
| The o1 generation (`o1-generation`) | Drafted | - | - |
| The R1 generation (`r1-generation`) | Drafted | - | - |
| Reasoning after R1 (`reasoning-after-r1`) | Drafted | - | - |
| Prefill and decode (`prefill-decode`) | Drafted | - | - |
| Continuous batching (`continuous-batching`) | Drafted | - | - |
| Paged attention (`paged-attention`) | Drafted | - | - |
| Speculative decoding (`speculative-decoding`) | Drafted | - | - |
| Long context (`long-context`) | Drafted | - | - |
| Agents and tool use (`agents-tools`) | Drafted | - | - |
| Model evaluation (`evaluation`) | Drafted | - | - |
| The frontier today (`frontier-today`) | Drafted | - | - |

## Other chapters

### Mathematics

| Chapter | Status | Survey form | Preparation |
| --- | --- | --- | --- |
| Projections (`projections`) | Pending | - | Covered in the `linear` frame |
| Least squares (`least-squares`) | Pending | - | Covered in the `linear` frame |
| Eigenvectors (`eigenvectors`) | Pending | - | - |
| Singular value decomposition (`svd`) | Pending | - | Covered in the `lora` frame |
| Low-rank approximation (`low-rank`) | Pending | - | Covered in the `lora` frame |
| Curvature and conditioning (`curvature`) | Pending | - | Covered in the `gradients` frame |
| Gaussians (`gaussians`) | Pending | - | - |
| Bayes' rule (`bayes`) | Pending | - | - |
| Priors and MAP (`priors-map`) | Pending | - | Covered in the `cross-entropy` frame |
| Statistical bias and variance (`statistical-bias-variance`) | Pending | - | - |

### Classical ML

| Chapter | Status | Survey form | Preparation |
| --- | --- | --- | --- |
| Ridge regression (`ridge`) | Drafted | - | - |
| Lasso regression (`lasso`) | Drafted | - | - |
| Discriminative and generative models (`discriminative-generative`) | Drafted | - | - |
| Naive Bayes (`naive-bayes`) | Drafted | - | - |
| Gaussian discriminant analysis (`gda`) | Drafted | - | - |
| SVMs and margins (`svm`) | Done | Yes | - |
| Kernel approximation (`kernel-approximation`) | Done | Yes | - |
| Neural tangent kernels (`ntk`) | Done | Yes | - |
| Nearest neighbours (`nearest-neighbours`) | Drafted | - | - |
| Metric learning (`metric-learning`) | Drafted | - | - |
| K-means (`k-means`) | Drafted | - | - |
| Expectation-maximization (`em`) | Drafted | - | - |
| Principal component analysis (`pca`) | Drafted | - | - |
| Decision trees (`trees`) | Drafted | - | - |
| Boosting (`boosting`) | Drafted | - | - |
| Bias-variance tradeoff (`bias-variance-tradeoff`) | Drafted | - | - |
| Double descent (`double-descent`) | Drafted | - | - |

### Deep networks

| Chapter | Status | Survey form | Preparation |
| --- | --- | --- | --- |
| Convolution (`convolution`) | Pending | - | - |
| LeNet (`lenet`) | Pending | - | - |
| AlexNet and the 2012 shift (`alexnet`) | Pending | - | - |
| VGG (`vgg`) | Pending | - | - |
| Inception (`inception`) | Pending | - | - |
| Batch norm (`batchnorm`) | Pending | - | Source pack ready |
| Regularisation (`regularisation`) | Pending | - | Covered in the `generalisation` frame |
| Data augmentation (`augmentation`) | Pending | - | Covered in the `representation` frame |
| Word2vec (`word2vec`) | Pending | - | Covered in the `embeddings` frame |
| RNNs (`rnn`) | Pending | - | - |
| LSTMs (`lstm`) | Pending | - | - |
| Sequence to sequence models (`seq2seq`) | Pending | - | - |
| Bahdanau attention (`bahdanau-attention`) | Pending | - | Covered in the `attention` frame |
| Autoencoders (`autoencoders`) | Pending | - | - |
| VAEs (`vae`) | Pending | - | - |
| GANs (`gan`) | Pending | - | - |
| Diffusion models (`diffusion`) | Pending | - | - |

### Attention and transformers

| Chapter | Status | Survey form | Preparation |
| --- | --- | --- | --- |
| BERT (`bert`) | Drafted | - | - |
| Sliding-window attention (`sliding-window`) | Drafted | - | - |
| Sparse attention (`sparse-attention`) | Drafted | - | - |
| Linear attention (`linear-attention`) | Done | - | Framed |
| State space models (`state-space-models`) | Drafted | - | - |
| Attention and state space hybrids (`hybrids`) | Drafted | - | - |

### Contrastive learning

| Chapter | Status | Survey form | Preparation |
| --- | --- | --- | --- |
| Triplet loss (`triplet`) | Done | - | - |
| SimCLR (`simclr`) | Done | - | - |
| MoCo (`moco`) | Done | - | - |
| SigLIP (`siglip`) | Done | - | - |
| Vision-language models (`vlm`) | Done | - | - |

### Model compression

| Chapter | Status | Survey form | Preparation |
| --- | --- | --- | --- |
| Attention transfer (`transfer`) | Done | - | - |
| Relational distillation (`relational`) | Done | - | - |
| Contrastive representation distillation (`crd`) | Done | - | - |
| Decoupled distillation (`decoupled`) | Done | - | - |
| The DeiT distillation token (`deit`) | Done | - | - |
| Patient and consistent teachers (`patient`) | Done | - | - |
| Self-distillation and DINO (`dino`) | Done | - | - |
| Sequence distillation (`sequence-kd`) | Done | - | - |
| Forward and reverse KL (`reverse-kl`) | Done | - | - |
| On-policy distillation (`on-policy`) | Done | - | - |
| Reasoning traces (`traces`) | Done | - | - |
| Magnitude pruning (`magnitude`) | Done | - | - |
| Lottery tickets (`lottery`) | Done | - | - |
| MobileCLIP (`mobileclip`) | Done | - | - |
| Number formats (`formats`) | Done | - | - |
| Post-training quantisation (`ptq`) | Done | - | - |
| Quantisation-aware training (`qat`) | Done | - | - |
| LoRA (`lora`) | Done | - | - |

### GPUs and memory

| Chapter | Status | Survey form | Preparation |
| --- | --- | --- | --- |
| CUDA kernels (`cuda-kernel`) | Pending | - | Covered in the `gpu-tiled-matmul` frame |
| CUDA blocks and grids (`cuda-blocks`) | Pending | - | Covered in the `gpu-tiled-matmul` frame |
| Shared memory (`shared-memory`) | Pending | - | Covered in the `gpu-tiled-matmul` frame |
| GPU synchronisation (`synchronisation`) | Pending | - | Covered in the `gpu-tiled-matmul` frame |
| Occupancy (`occupancy`) | Drafted | - | - |
| Coalesced access (`coalescing`) | Drafted | - | - |
| Naive matmul (`naive-matmul`) | Pending | - | Covered in the `gpu-tiled-matmul` frame |
| Matmul tiled for caches (`cache-tiled-matmul`) | Pending | - | Covered in the `gpu-tiled-matmul` frame |
| Matmul tiled for GPUs (`gpu-tiled-matmul`) | Drafted | - | Framed |
| Tensor cores (`tensor-cores`) | Drafted | - | - |
| Loss scaling (`loss-scaling`) | Drafted | - | - |
| Attention reads and writes (`attention-io`) | Drafted | - | - |
| The matrix that does not fit (`attention-matrix`) | Drafted | - | - |
| Tile attention (`attention-tiling`) | Drafted | - | - |
| The softmax obstacle (`softmax-tiling-problem`) | Drafted | - | - |
| Online softmax (`online-softmax`) | Done | - | - |
| FlashAttention (`flashattention`) | Done | - | Framed |
| FlashAttention backward (`flashattention-backward`) | Done | - | - |
| FlashAttention-2 (`flashattention-2`) | Drafted | - | - |
| FlashAttention-3 (`flashattention-3`) | Drafted | - | - |
| After FlashAttention-3 (`flashattention-later`) | Drafted | - | - |
| Triton (`triton`) | Drafted | - | - |
| torch.compile (`torch-compile`) | Drafted | - | - |
| Profiling GPU work (`profiling`) | Drafted | - | - |
| GPU interconnects (`interconnects`) | Drafted | - | - |
| Collective communication (`collectives`) | Drafted | - | - |
| Data parallelism (`data-parallel`) | Drafted | - | - |
| Tensor parallelism (`tensor-parallel`) | Drafted | - | - |
| Pipeline parallelism (`pipeline-parallel`) | Drafted | - | - |
| Expert parallelism (`expert-parallel`) | Drafted | - | - |
| ZeRO (`zero`) | Drafted | - | Framed |
| Fully sharded data parallelism (`fsdp`) | Drafted | - | - |

### Scale and frontier models

| Chapter | Status | Survey form | Preparation |
| --- | --- | --- | --- |
| Emergent abilities debate (`emergence`) | Drafted | - | - |
| Training compute by year (`training-compute`) | Drafted | - | Framed |
| FLOPs per dollar (`flops-dollar`) | Drafted | - | - |
| Power and energy (`power`) | Drafted | - | - |
| Algorithmic progress (`algorithmic-progress`) | Drafted | - | - |
| What compute jumps enabled (`compute-milestones`) | Drafted | - | - |
| Constitutional methods (`constitutional`) | Drafted | - | - |
| Benchmark contamination (`contamination`) | Drafted | - | - |
| Interpretability (`interpretability`) | Drafted | - | - |

Status comes from [status.json](status.json). Chapter scope and source preparation follow the [spine](SPINE.md).
