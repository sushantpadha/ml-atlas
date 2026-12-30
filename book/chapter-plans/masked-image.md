---
title: "Masked image modelling"
part: 4
tier: short
status: reviewed
map-parent: representation
question: "What can hidden patches teach an encoder without labels?"
essence: "Encode visible patches and score the decoder on the pixels the encoder could not see."
graph-edges:
  needs: [representation, vit, bert]
  coveredBy: [representation]
  sameIdea:
    - { to: bert, why: "Both use the visible input to predict withheld parts, with different target spaces and masking ratios." }
research:
  pack: true
  sources: [mae, simmim, beit, contextenc, dae, vit, bert, simclr, ibot, park23-ssl, zhang22-mask, dinov2, bishop]
---

## Topics

- hide: Learning from hidden patches
- pipeline: The encoder and the decoder
- target: What the loss rewards
- ratio: Why three quarters are hidden
- agreement: Compared with two agreeing crops
- evidence: Frozen and fine-tuned results
- collapse: Appendix: How much the visible patches can help
- alternatives: Appendix: Other targets and decoders
- costs: Appendix: Operations and training time
- further: Appendix: Transfer, learned behaviour and hybrids
