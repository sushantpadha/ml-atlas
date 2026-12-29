# Chapter tracker

Use the [progress table](PROGRESS.md#0-mathematics) for page status, the [spine](SPINE.md) for scope and source preparation, and the [writing brief](briefs/write.md) for the batch workflow.

## TinyCLIP

Start with the core chapters and companion walkthroughs. Use the [TinyCLIP handoff](HANDOFF-TINYCLIP.md) for the next pass. After survey batch 2, 57 of 81 stops have a page. The ledger marks 29 `done`, 3 `reviewed` (`clip`, `structured`, `affinity`), 25 `drafted`, and 24 `planned`. Across all 237 chapters: 65 `done`, 3 `reviewed`, 112 `drafted`, and 57 `planned`.

### Core chapters

1. [CLIP and its two towers](../src/chapters/clip.mdx) derives the image-to-text and text-to-image training losses.
2. [Soft labels](../src/chapters/soft-labels.mdx) explains what teacher probabilities transfer.
3. [Affinity mimicking](../src/chapters/affinity.mdx) applies soft targets to both directions of the batch score matrix.
4. [Structured pruning](../src/chapters/structured.mdx) explains how removing heads and channels shrinks the two towers.

The four surveys are drafted or reviewed (`clip`, `structured`, and `affinity` passed initial checks and await deep technical review). The method has shorter companion pages on [learnable masks](../src/chapters/learned-masks.mdx), [weight inheritance](../src/chapters/inheritance.mdx) and [progressive compression](../src/chapters/stages.mdx). [The paper walkthrough](../src/chapters/paper.mdx) and [the repository walkthrough](../src/chapters/repository.mdx) connect those chapters to TinyCLIP's reported experiments and code.

### Missing pages

The prerequisite queue has 24 missing pages. Resume it after the core pass.

| Pages | Chapters and preparation |
| --- | --- |
| 4 packed surveys | Maximum likelihood (`mle`), initialisation (`initialisation`), backprop and autodiff (`backprop`), Adam (`adam`). |
| 6 short foundations | Random variables, expectation, sampling, variance and Monte Carlo have packs. MLP needs a short pack. |
| 14 satellites | Entropy and KL divergence (cross-entropy), activations and residual connections (initialisation), chain rule (backprop), layer norm (batch norm), throughput, CPU and GPU, SIMT and warps (roofline), momentum and learning rate decay (SGD), AdamW and warmup (Adam). Entropy has its own pack. |

Use Codex for drafting and technical verification and Helium for light style reviews in this queue. Keep the six foundations short and the starter exercises unsolved.

### Survey upgrades

- Five chapters from the original packed list already have short pages. Expand gradients, linear regression, logistic regression, generalisation and position information after the first drafts.
- The roofline and batch norm packs cover missing tour prerequisites. Temperature, representation learning and FitNets still need packs. Follow the spine for their scope.
- The TinyCLIP paper walkthrough, repository walkthrough, experiment and results pages are already present.

## Integrated surveys

| Batch | Chapters |
| --- | --- |
| Pilots | SVM, kernels, kernel approximation, neural tangent kernels, attention, InfoNCE, cross-entropy, SGD |
| 1 | Softmax regression, Transformer block, GPT, CLIP |
| 2 | Vision Transformer, Structured pruning, Soft labels, Affinity mimicking |

The [chapter review notes](reviews/) record what passed and what remains to verify. Integrated survey drafts still await deep technical review.

## Attention to Modern LLMs

Finish the TinyCLIP first drafts before returning to the LLM surveys. The spine lists the remaining frames, including embeddings, KV cache, decoding, MoE, Chinchilla, policy gradients, RLHF, GRPO and test-time compute. Check [the progress table](PROGRESS.md) for the existing pages.
