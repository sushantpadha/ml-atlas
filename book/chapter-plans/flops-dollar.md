---
title: "FLOPs per dollar"
part: 7
tier: standard
status: reviewed
map-parent: training-compute
question: "Why does hardware cost per operation matter to model scale?"
essence: "A run costs its operation count divided by the operations bought per dollar, which depends on the chip's peak speed, the share of it the run achieves and the hourly price. Spending rises when compute grows faster than work per dollar, and two costs compare only if they count the same items in the same number format."
graph-edges:
  needs: [training-compute]
  coveredBy: [training-compute]
  sameIdea:
    - { to: roofline, why: "The share of peak speed you reach is a factor in every bill." }
research:
  pack: false
  sources: [deepseekv3, trainingcost, epochtrends, epochhardware, gpt4]
---

## Topics

- price: Operations per dollar (main result)
- race: Growth of compute, work per dollar and spending
- which: Definitions of training cost and of FLOP

## Left to other chapters

- training-compute: estimating the operation count of a run
- power: energy and power
- roofline: what bounds the speed a program achieves
- precision: computing with 16-bit numbers
- algorithmic-progress: needing fewer operations for the same result
