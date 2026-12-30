---
title: "Affinity mimicking"
part: 5
tier: full
status: reviewed
tour: true
map-parent: families
question: "What if the classes change every batch?"
essence: "Match the teacher's distributions across the current images and texts in both directions."
graph-edges:
  needs: [clip, families, t-squared]
  sameIdea:
    - { to: soft-labels, why: "The target is a distribution of teacher preferences." }
research:
  pack: true
  sources: [tiny, tiny-supp, repo, clip, kd, pkt, albef, dime-fm, bishop, clipkd, clipkd-code, mobileclip]
---

## Topics

- problem: Hard targets for image-text retrieval
- loss: Bidirectional cross-entropy
- example: Row and column probabilities for three pairs
- gradient: Gradient and identifiability of the logits
- temperature: Temperature and gradient scale
- alternatives: Feature regression and cached targets
- inheritance: Weight inheritance in both towers
- stages: Progressive compression and recovery
- evidence: Loss ablations
- limits: Limits and open questions
- appendix: Replay costs and the initialisation experiment

## Old plan, to trim

**Essence.** Each image defines a distribution over the captions in its batch, and each caption defines one over the images. Matching both families of teacher distributions determines the student's score matrix up to one additive constant, even when the two models use different embedding widths.

**Question.** If the candidate classes change every batch, what can a smaller pair of encoders imitate, and which weights should initialise them?

**Main result.** For the same ordered batch of $B$ pairs, form $S_m=50U_mV_m^\top$ with unit rows for each model $m$. Let $P_m,R_m$ be its row and column softmaxes in image-by-text order. Average teacher-to-student cross-entropies over both directions and anchors. For a fixed teacher the student logit gradient is
$(P_s-P_t+R_s-R_t)/(2B)$.
Each excess loss is a nonnegative KL. For finite scores, zero excess requires and suffices for $S_s-S_t$ to be constant along every row and every column, hence constant on the whole grid. Apply the log-odds result twice. A narrower student may fail this condition. For $B=1$ the gradient vanishes. A common orthogonal transformation of both student towers preserves every score.

**Sections.**

1. **Introduction and history of image-text distillation.** Return to CLIP's off-diagonal cell. A second plausible caption gets zero target mass under the diagonal loss. DIME-FM uses a fixed teacher's conditional probabilities in both retrieval directions (v1, pp. 3-4). TinyCLIP combines this objective with weight inheritance and shrinks both towers.
2. **Bidirectional cross-entropy and identifiability.** Work the cell under both models, differentiate and prove the result. Add a different constant to each row to show what one direction misses.
3. **Feature regression and cached teacher embeddings.** With hard CLIP supervision on CC3M+12M, CLIP-KD's ViT-T/16 reaches 34.2% ImageNet top-1 with feature regression versus 31.9% with distribution matching. MobileCLIP stores teacher embeddings and crop parameters. Recompute the probabilities after shuffling because the denominators change.
4. **Manual and automatic weight inheritance.** Trace a compatible checkpoint through leading image channels and selected text layers. For automatic selection use the coupled masks derived in `structured`. Distinguish the source of weights from the teacher supplying targets.
5. **Progressive compression and recovery.** In Algorithm 1 the original teacher supervises every stage. Start with the previous checkpoint, optimise masks and weights for 3,000 steps, compact, then continue distillation. On LAION the stages retain 75%, 50% and 25% of the original parameters over 6, 16 and 16 epochs. The cuts therefore remove a quarter, a third and a half of the preceding model, respectively.
6. **Controlled comparisons and limits.** Read ImageNet top-1 within each ablation. Affinity gives 55.5% versus 53.4% for hard targets. Adding cross-modal terms reaches 56.2%. In a separate comparison, accuracy rises from 37.8% without inheritance to 54.0% with manual selection and 54.9% with learned masks. At two total epochs, going through 50% before 25% gives 49.0% versus 47.0% directly. Equal epochs allow different compute.

**Appendix.** Compare replay costs and design a loss-by-initialisation experiment.

**Neighbours.** Cover `clip-kd`, `mobileclip`, `inheritance` and `stages`. Leave launch settings to `repository`.

**Sources.** `tiny`, pp. 3-5 and 7-8, gives the method and Tables 2-4 and 6. `tiny-supp`, pp. 1-2, Figure 7 and Table 10, gives the scale sweep and mixtures. `clipkd`, pp. 3-5, and `mobileclip`, pp. 3 and 6, test alternatives. Derive the finite-batch result here using Bishop, pp. 229-230, and Murphy, pp. 84-85.

**Open points.** Use the retained fractions and epoch counts in Section 4.1. Algorithm 1 switches between retained and removed fractions. TinyCLIP Equation 1 and CLIP-KD Equation 10 sum the directions. Both released implementations average them, which halves the affinity term relative to a fixed mask penalty. Table 2's single-modality contrast differs from feature regression. Tables 2 and 3 give different ImageNet accuracies for apparently similar manual-inheritance runs (55.5% and 54.0%). Keep comparisons within each table. With the released integer stride, successive cuts from 12 to 9 and then 6 layers retain original layers 0 through 5, while a direct cut to 6 retains the even-indexed layers (`weight_inherit.py`, lines 81-86).

## Old frame lines that differ, to trim

1. **Introduction and history of image-text distillation.** Return to CLIP's off-diagonal cell. A second plausible caption gets zero target mass under the diagonal loss. Wu et al. use the teacher's conditional probabilities for both retrieval directions.

**Open points.** Read the decreasing percentages under Algorithm 1 as fractions retained. Section 4.1 specifies the epoch counts. Equation 1 sums directions. Averaging halves the loss relative to a fixed mask penalty. Table 2's single-modality contrast differs from feature regression. The released integer stride keeps layers 0 through 8 when reducing 12 to 9 (`weight_inherit.py`, lines 81-86).
