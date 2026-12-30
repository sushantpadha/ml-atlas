---
title: "ZeRO"
part: 6
tier: standard
status: reviewed
map-parent: data-parallel
question: "How can data parallel training avoid replicating every training state?"
essence: "Shard optimiser state, gradients and, at higher stages, parameters across workers."
graph-edges:
  needs: [data-parallel]
  sameIdea:
    - { to: collectives, why: "The optimiser runs between the reduce-scatter and the all-gather." }
research:
  pack: false
  sources: [zero-paper, parameter-server, cross-replica-sharding, scaling-gpus]
---

## Topics

- copies: Redundancy in data parallelism
- middle: Updating between the halves of an all-reduce
- table: The three stages
- stage3: Sharding the parameters
- same: What stays the same and what does not
- evidence: What was measured

## Old plan, to trim

**Essence.** A training step can be split across GPUs by examples, by the width of each layer or by depth, and each cut sends a different tensor. Splitting by examples sends the least when batches are large but copies the whole training state. ZeRO removes the copies by giving each parameter's update one owner, and its first two stages add no traffic.

**Question.** A model's training state does not fit on one GPU. What should be divided, and what does each choice cost?

**Main result.** Let $N$ GPUs train $\Psi$ parameters.
- *All-reduce.* Without compression, some GPU must communicate at least $2\frac{N-1}N\Psi$ numbers. For each number, $N-1$ messages are needed to form the sum and $N-1$ more to spread it. A ring attains this as a reduce-scatter followed by an all-gather.
- *ZeRO.* If the update acts on each coordinate separately, it can run between the halves on $\Psi/N$ coordinates per GPU. The iterates are unchanged, traffic stays $2\Psi$, and state falls from $16\Psi$ bytes to $2\Psi+14\Psi/N$. Sharding the parameters too gives $16\Psi/N$ for $3\Psi$ traffic.

**Sections.**
1. Introduction and history: data parallel SGD, model parallelism, ZeRO (2019).
2. Memory of a training step: the 16 bytes, and activations separately.
3. Links and the cost model: time $a+V/\beta$ per message.
4. Collectives and the all-reduce bound: first result.
5. Data parallelism: identical iterates, and the tokens needed per GPU.
6. Sharding the state: second result, in three stages.
7. Tensor parallelism: cut the width when one layer or batch is too large.
8. Pipeline parallelism: cut the depth. Idle share $(K-1)/(M+K-1)$ for $K$ stages and $M$ microbatches.
9. Choosing the cut: one table of operations per byte sent.
10. Evidence: ZeRO's memory table, FSDP, Megatron's combinations.
11. Limits: latency, stragglers, failures, activations.

**Appendix.** Ring trace, tree algorithms, FSDP prefetching, interleaved schedules, activation partitioning.

**Neighbours.** Covers `collectives`, `data-parallel`, `tensor-parallel`, `pipeline-parallel`, `fsdp`. Add `interconnects`. Title it "Distributed training and ZeRO", keeping the id. `moe` owns `expert-parallel`, `sgd` batch size, `checkpointing` activations, `ptq` precision.

**Sources.**
- `caqa-6e` pp. 987-988: bisection bandwidth. P. 649: all-reduce exercise. No book on hand covers ZeRO.
- `ring` pp. 4-10: bound and algorithm.
- `zero-paper` pp. 7-14: state, stages, traffic.
- `megatron` pp. 4-5, `gpipe` pp. 4-5, `megatron2` pp. 2-4: the other cuts.
- `fsdp-paper` pp. 3-10: practice. `scaling-gpus`: parallelism rooflines.

**Open points.**
- Table in section 9, derived by us for float16, an MLP width of $4d$, $T$ tokens per GPU (data) and full overlap: data $1.5T$, tensor $4.5d/N$, pipeline $18dL/N$ operations per byte sent. H100 balance on NVLink is about 2,200, so width 4,096 supports about 8 GPUs. Check against `scaling-gpus`.
- The old chapter needs 2,200 tokens, since it overlaps only the backward pass. Full overlap gives 1,466. Choose one.
- The bound covers all-reduce, not training. We found no proof that $3\Psi$ is minimal for stage 3.
- "Unchanged" fails for optimisers that couple coordinates, and for rounding.
- Ring counts leave out latency, which grows with $N$.
