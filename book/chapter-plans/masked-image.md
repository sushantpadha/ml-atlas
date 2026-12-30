---
title: "Masked image modelling"
part: 4
tier: short
status: reviewed
map-parent: representation
question: "What can hidden patches teach an encoder without labels?"
essence: "A masked autoencoder hides most patches of an image, encodes only the visible ones and trains a small decoder to predict the pixels of the hidden ones. Under squared error the best prediction is their mean given what is visible, so the visible patches lower the loss only where they change that mean."
graph-edges:
  needs: [representation, vit]
  coveredBy: [representation]
  sameIdea:
    - { to: autoencoders, why: "Both train an encoder and a decoder to reconstruct an input. A masked autoencoder shows the encoder only a quarter of the patches, so copying cannot solve the task." }
    - { to: bert, why: "Both hide part of the input and train the model to predict it from the rest. BERT selects about 15 percent of the tokens and classifies each, while a masked autoencoder hides 75 percent of the patches and regresses their pixels." }
  tradesOff:
    - { to: dino, why: "With ViT-B on ImageNet, SimMIM gave a better start for fine-tuning than DINO (83.8 against 82.8 percent) and much weaker features for a frozen linear classifier (56.7 against 78.2).", source: simmim }
research:
  pack: true
  sources: [mae, simmim, beit, contextenc, dae, vit, bert, simclr, ibot, park23-ssl, zhang22-mask, dinov2, bishop]
---

## Topics

- hide: Learning from hidden patches
- pipeline: The encoder and the decoder
- target: What the loss rewards (main result)
- ratio: Why three quarters are hidden
- agreement: Compared with two agreeing crops
- evidence: Frozen and fine-tuned results

## Appendix

- collapse: How much the visible patches can help
- alternatives: Other targets and decoders
- costs: Operations and training time
- further: Transfer, learned behaviour and hybrids

## Left to other chapters

- representation: linear probing and collapse under plain agreement
- vit: patches, positions and the class token
- bert: masked prediction on text
- simclr: the two-view contrastive loss
- dino: the moving-average teacher
- autoencoders: reconstruction through a compressed code
