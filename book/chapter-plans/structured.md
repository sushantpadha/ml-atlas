---
title: "Structured pruning"
part: 5
tier: full
status: reviewed
tour: true
map-parent: redundancy
question: "Why can sparse weights leave runtime unchanged?"
essence: "Removing whole heads or channels shrinks the dense operations themselves."
graph-edges:
  needs: [redundancy, heads]
  coveredBy: [redundancy]
research:
  pack: true
  sources: [prunedheads, tiny, tiny-supp, repo, obd, han, li-filters, lottery, liu-rethink, blalock20, voita19, concrete, cofi, ampere, murphy]
---

## Topics

- why: Dense matrix shapes and pruning
- cost: Parameter counts and dense arithmetic
- selection: Pruning scores and initialisation controls
- channel: Feed-forward channel compaction
- head: Attention head compaction
- shared: Compaction of the residual stream
- choose: Head importance and learned gates
- evidence: Learned dimensions and measured throughput
- limits: Limits and open questions
- curvature: Appendix: Diagonal curvature
- counting-code: Appendix: Parameter counting in the release

## Old plan, to trim

**Essence.** A binary gate on a hidden unit or attention head selects matching slices of adjacent linear maps. Removing those slices implements the gated function with smaller dense matrices, provided the residual width and each surviving head's width stay fixed.

**Question.** How can a student learn which weights to inherit under a shared parameter budget for two encoders?

**Main result.** With row inputs, elementwise activation $\phi$ and a binary mask retaining indices $J$, expand
$\phi(XW_1+b)\operatorname{diag}(m)W_2$
as a sum over hidden units. The surviving terms give exactly $\phi(XW_1[:,J]+b[J])W_2[J,:]$. Deleting one unit saves $2d$ weights and one bias at residual width $d$. Expand the attention output as a sum of independently computed heads followed by their output blocks. Removing one width-$d_h$ head deletes its query, key and value columns and matching output rows, saving $4dd_h$ weights before biases. Disable dropout for both comparisons. Equality holds with the masked network. Accuracy against the original remains an empirical question.

**Sections.**

1. **Introduction and history of pruning.** Start with Han et al.'s train, prune and retrain procedure. A scalar zero leaves the dense product's dimensions unchanged. Michel et al.'s head ablations suggest a unit of removal that changes them.
2. **Parameter counts and dense arithmetic.** At total attention width $d$ and intermediate width $f$, count $4d^2+2df$ projection weights and $2BN^2d$ additional attention multiply-accumulates. High cost alone gives no evidence of redundancy.
3. **Magnitude pruning and initialisation controls.** Rescale successive bias-free ReLU layers by $c$ and $1/c$ for $c>0$. The same function gives different magnitude rankings. Compare original and fresh initialisations under a fixed lottery ticket mask. TinyCLIP inherits trained values.
4. **Compaction of feed-forward layers and attention heads.** Prove both identities. Then trace a residual channel through all layers of one tower. Its shared mask must also cover normalisation and projections. Exact residual-width compaction requires normalising over the retained coordinates in both networks.
5. **Hard-concrete gates and expected parameter count.** For uniform $u$ in $(0,1)$, stretch $\sigma((\operatorname{logit}u+a)/b)$ to $[l,r]$ with $l<0<1<r$ and clip. For log parameter $a$ and temperature $b>0$, solving the positive-gate inequality gives $\sigma(a-b\log(-l/r))$. Sum survival probabilities over weights in both towers. Multiply only for independent gates.
6. **Learned masks and measured throughput.** Compare the retained image and text widths of 537 and 508 against 768 and 512. Table 9 averages head counts across layers, which explains the reported 9.3 heads. Use Michel et al.'s batch-size experiment and TinyCLIP's measured throughput to compare arithmetic savings with speed. TinyCLIP's automatically pruned 45M vision tower halves parameters and multiply-accumulates relative to its teacher and runs at 1.5 times the measured throughput.

**Appendix.** Derive the diagonal curvature criterion and work a shared-gate count.

**Neighbours.** Cover `redundancy`, `magnitude`, `lottery` and `learned-masks`. Return the compact checkpoint to `affinity` for recovery and subsequent cuts.

**Sources.** Bishop, p. 269, motivates curvature. Murphy, p. 558, gives head layout. `han`, pp. 3-5, `lottery`, pp. 2 and 4, and `prunedheads`, pp. 3 and 6-7, give controls. `concrete`, pp. 4-6, derives gate probabilities. `tiny`, p. 4, and `tiny-supp`, pp. 1-2, give the masks and retained dimensions.

**Open points.** Define $p,q$ as expected and target fractions removed. Equation 7 uses $p-q$ and its square. The pooled code uses $\max(q-p,0)$ and its square (`train.py`, lines 260-287). Equation 8 uses $p$ for the fraction kept. A deterministic mask can miss the expected count. The released prune routine also scales final projection weights by retained residual-width gates. The masked forward pass uses the retained coordinates for normalisation without scaling them. This code comparison has not been tested on a checkpoint.

## Old frame lines that differ, to trim

4. **Compaction of feed-forward layers and attention heads.** Prove both identities. Then trace a residual channel through all layers of one tower. Its shared mask must also cover normalisation and projections. Changing the normalisation width changes the statistics.
6. **Learned masks and measured throughput.** Compare the retained image and text widths of 537 and 508 against 768 and 512. Table 9 averages head counts across layers, which explains the reported 9.3 heads. Use Michel et al.'s batch-size experiment to test whether fewer heads imply proportional speedups.

**Open points.** Define $p,q$ as expected and target fractions removed. Equation 7 uses $p-q$ and its square. The pooled code uses $\max(q-p,0)$ and its square (`train.py`, lines 260-287). A deterministic mask can miss the expected count.
