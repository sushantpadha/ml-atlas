---
title: "Read the TinyCLIP paper"
part: 8
tier: full
status: done
tour: true
map-parent: tour
question: "Which experiment supports each design choice?"
essence: "Separate the evidence for the loss, the starting weights and the compression schedule."
graph-edges:
  needs: [stages, clip-kd, noise]
  specialCaseOf:
    - { to: clip, why: "TinyCLIP compresses CLIP's dual-encoder family using affinity mimicking and weight inheritance while keeping its contrastive objective.", source: tiny }
research:
  pack: false
  sources: [tiny, tiny-supp, clipkd, softloss]
---

## Topics

- question: Three changes at once
- recipe: What the three ingredients are
- evidence: One comparison per decision
- temperature: Where the factor 50 came from
- judge: Read the headline last

## Old plan, to trim

**Core.** Shrinking both towers changes the loss, starting weights and training schedule at once. Read one controlled comparison per decision before judging the final checkpoint. Each table answers a narrower question than the headline result.

**Form.** Heavy. Build an evidence table with controls, intervention, metric and missing comparison.

**Math.** Preview affinity as matching both conditional distributions, inheritance as copying a subnetwork and stages as successive reductions. Compute ImageNet percentage-point differences within rows of evidence. Compare 55.5 against 53.4 for loss, 54.0 and 54.9 against 37.8 for initialisation, and 49.0 against 47.0 at equal total epochs. Never add the gains.

**Resources.** Tiny p. 3 sec. 3.1 Eqs. 1-3 for targets, pp. 4-5 sec. 3.3 and Algorithm 1 for stages, p. 6 Table 1 for model names, p. 7 Tables 2-4 and p. 8 Table 6 for controls. [tiny-supp](https://openaccess.thecvf.com/content/ICCV2023/supplemental/Wu_TinyCLIP_CLIP_Distillation_ICCV_2023_supplemental.pdf) p. 1 Appendix A Fig. 7 reports the sweep that selects inverse temperature 50 for the inherited ViT-40M/32 after one LAION epoch. Appendix B Table 8 gives the training settings. Clipkd p. 5 Table 1 supplies the feature alternative.

**Figures.** Draw three paired comparisons with separate baselines and epoch labels.

**Boundaries.** Recall noise. Leave the matched experiment to clip-kd. Tiny's single-modality contrast in Table 2 differs from feature MSE. The best scale in this one-epoch sweep need not transfer to another batch size.
