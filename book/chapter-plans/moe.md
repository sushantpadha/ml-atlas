---
title: "Mixture of experts"
part: 3
tier: standard
status: reviewed
map-parent: transformer-mlp
question: "How can a model raise parameter count without using every parameter for each token?"
essence: "A router sends each token to a small subset of expert MLPs, so active compute grows slower than total parameters."
graph-edges:
  needs: [transformer-mlp, softmax]
  sameIdea:
    - { to: k-means, why: "A router sends each token to its best matching experts, as a point picks its centre." }
    - { to: trees, why: "A tree sends an input down one path. A router sends a token down a few learned ones." }
    - { to: sparse-attention, why: "Both spend compute on a chosen subset and skip the rest." }
    - { to: attention, why: "A router scores experts as a query scores keys, then keeps only the best few." }
  generalises:
    - { to: transformer-mlp, why: "Sparse mixture-of-experts routes each token through a subset of parallel MLP experts to decouple total capacity from per-token FLOPs.", source: sparsemoe }
research:
  pack: false
  sources: [mixtral, switch, sparsemoe, deepseekmoe]
---

## Topics

- idle: Conditional feed-forward computation
- route: Top-k routing
- balance: Load balancing and capacity
- bill: Parameter storage and routing behaviour

## Old plan, to trim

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
