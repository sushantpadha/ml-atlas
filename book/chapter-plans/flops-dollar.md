---
title: "FLOPs per dollar"
part: 7
tier: standard
status: reviewed
map-parent: training-compute
question: "Why does hardware cost per operation matter to model scale?"
essence: "Falling cost per usable operation can raise affordable training compute, subject to utilisation and system costs."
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

- price: Operations per dollar
- race: Growth of compute, work per dollar and spending
- which: Definitions of training cost and of FLOP

## Old plan, to trim

Convert a specified bill into compute per dollar. Separate training cost from hardware price.
