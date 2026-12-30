---
title: "MoCo"
part: 4
tier: standard
status: published
map-parent: infonce
question: "How can a small batch supply many negatives?"
essence: "MoCo compares each query with a queue of keys from recent batches, so the number of negatives does not depend on the batch size. A slow moving average of the query encoder produces the keys, which keeps old and new keys comparable."
graph-edges:
  needs: [infonce]
  sameIdea:
    - { to: adam, why: "Both keep an exponential moving average, of gradients in Adam and of encoder weights in MoCo." }
  tradesOff:
    - { to: simclr, why: "A momentum queue supplies many negatives without SimCLR's huge batch. In exchange, its keys come from slightly older copies of an encoder, so that encoder must change slowly for them to stay comparable.", source: moco }
research:
  pack: false
  sources: [moco]
---

## Topics

- cost: Negatives without backpropagation
- queue: A queue of past keys
- momentum: The momentum encoder (main result)
- queue-evidence: Measured returns on additional negatives
- step: One update and batch statistics

## Left to other chapters

- infonce: the loss, its optimal score, and how the number of candidates limits the gain over guessing
- simclr: negatives from the current batch, and the choice of augmentations
- representation: linear probing
- dino: a moving-average teacher without negatives
- noise: false negatives
