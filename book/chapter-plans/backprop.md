---
title: "Backprop and autodiff"
part: 2
tier: full
status: reviewed
tour: true
map-parent: mlp
question: "How do we find every weight gradient without repeating the whole calculation?"
essence: "Reverse-mode differentiation reuses intermediate derivatives while passing gradients backward through the computation graph."
graph-edges:
  needs: [gradients, chain, mlp]
  specialCaseOf:
    - { to: chain, why: "Backpropagation is reverse-mode automatic differentiation applied to the scalar loss of a neural network." }
research:
  pack: true
  sources: [baydin-ad, linnainmaa-ad, pytorch-autograd-docs, sublinear]
---

## Topics

- problem: Gradients of programs with many inputs
- history: Reverse accumulation from 1960 to 1986
- graphs: Programs as computational graphs
- modes: Forward and reverse accumulation
- recursion: The adjoint recursion
- network: Backpropagation in a multilayer network
- cost: Operation count of the backward sweep
- memory: Memory and checkpointing
- systems: Automatic differentiation systems
- evidence: Measured cost and gradient checks
- limits: Limits of backpropagation
- appendix-convolution: Appendix: the backward rule of a convolution
- appendix-recursive: Appendix: recursive checkpointing
- appendix-order: Appendix: orders between forward and reverse
- appendix-implicit: Appendix: implicit differentiation

## Old plan, to trim

**Essence.** The derivative of a scalar output with respect to an intermediate value is the sum, over the operations that use it, of their own derivatives times a local slope. Visiting the graph once in reverse therefore yields every partial derivative, at a small multiple of the cost of one evaluation, provided the forward values are still available.

**Question.** The student can apply the chain rule to a chain of layers, but not to shared values, and cannot bound the cost or say what must be stored.

**Main result.** Let a program compute v_1,...,v_m in topological order from differentiable elementary operations, with scalar output v_m. Set vbar_m = 1 and vbar_i = sum over consumers j of vbar_j dv_j/dv_i. Then vbar_i = dv_m/dv_i for all i, and if every operation has a backward rule costing at most omega - 1 times the operation, value and gradient together cost at most omega times the forward pass. For arithmetic, omega is 3 counting multiplications and divisions, and 5 counting all operations. Proof: reverse induction, perturbing v_i and holding other earlier values fixed. The sum over paths gives a second view.

**Sections.**
1. *Introduction and history.* Control theory, Linnainmaa, Werbos, Speelpenning, Rumelhart, Hinton and Williams.
2. *Programs as computational graphs.* Makes "intermediate value" precise. Expanding all paths is the natural attempt and grows exponentially.
3. *Forward and reverse accumulation.* The two orders of one Jacobian product: JVP costs one pass per input, VJP one per output.
4. *The adjoint recursion.* Main result and proof, on a small graph with a shared node.
5. *Backpropagation in a multilayer network.* Matrix form, batched, with shapes. Weight gradients are outer products.
6. *Operation count.* The bound, and why Jacobians with many outputs are not cheap.
7. *Memory and checkpointing.* The recursion needs forward values. Segments of length sqrt(n) store O(sqrt(n)) for one extra forward pass.
8. *Automatic differentiation systems.* Tape against source transformation, custom rules, Hessian-vector products.
9. *Evidence.* Measured gradient-to-forward time and memory, gradient checks.
10. *Limits.* Discrete choices, kinks, truncated recurrences, biological plausibility.

**Appendix.** Convolution VJPs, logarithmic checkpointing, NP-hardness of optimal accumulation, implicit differentiation.

**Neighbours.** `gradients` counts cost for a chain of layers and owns finite differences and kinks. This chapter proves the graph version. `initialisation` owns the size of the products. Covers `chain` and `checkpointing`. The table also gives `chain` to `gradients`: assign it here.

**Sources.**
- Murphy, 13.3 pp. 468-476: both modes, VJPs, graphs.
- Bishop, 5.3 pp. 261-268, efficiency p. 266: classical derivation and O(W) count.
- `rhw86`: original popular paper.
- `griewank-who`, pp. 1-3 history, pp. 8-9 cost and memory: theory and credit.
- `baydin-ad`: survey of systems.
- `chen-sublinear`, pp. 4-6, 8: checkpointing.

**Packed.** `.sources/packs/backprop.md` settles the open points. Linnainmaa's reverse sweep (1976) served rounding-error analysis, Werbos's thesis (1974) served statistical models, and his application to networks dates from 1981. The normalisation VJP in the pack's appendix goes to `batchnorm`.

## Old frame lines that differ, to trim

Pages are PDF pages, as printed by `tools/sources.py page`. Names in backticks after a source are its text name there. "Ours" marks a standard step or number computed for this frame. "Not opened" marks a source named from memory.

**Main result.** Let a program compute v_1,...,v_m in topological order from differentiable elementary operations, with scalar output v_m. Set vbar_m = 1 and vbar_i = sum over consumers j of vbar_j dv_j/dv_i. Then vbar_i = dv_m/dv_i for all i, and the sweep visits each edge once, so its cost is at most omega times the forward cost, with omega fixed by the operation set. Proof: reverse induction, perturbing v_i and holding other earlier values fixed. The sum over paths gives a second view.

**Appendix.** Convolution and normalisation VJPs, logarithmic checkpointing, NP-hardness of optimal accumulation, implicit differentiation.

**Open points.**
- Credit is disputed. Separate reverse accumulation (Linnainmaa), its use in networks (Werbos) and the demonstration of learned features (1986). `linnainmaa76`, `werbos-roots` and `baur-strassen83` hold HTML error pages, so fetch real copies.
- `rhw86` has no text layer beyond the footer. OCR it.
- Fix omega with its operation set before quoting a number, since 3, 4 and 5 all circulate.
- sqrt(n) assumes equal layers in a chain.
- Likely mistakes: overwriting where a shared node must add, equating backprop with gradient descent.
