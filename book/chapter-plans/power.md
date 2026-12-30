---
title: "Power and energy"
part: 7
tier: standard
status: reviewed
map-parent: training-compute
question: "What physical costs accompany more accelerator FLOPs?"
essence: "A training run's energy is the number of chips times the run time times the average power of each chip, times an overhead for the building. The shorter the time over which that energy is spent, the more power is needed, so a site can limit a large run even when electricity is a small part of its cost."
graph-edges:
  needs: [training-compute]
  coveredBy: [training-compute]
  sameIdea:
    - { to: bandwidth, why: "A program limited by bandwidth leaves arithmetic units waiting. A waiting chip draws less than its rated power, so rated power overstates the energy of a run." }
research:
  pack: false
  sources: [patterson, gpt3, llama3, llamacard, epochpower, epochtrends, trainingcost, dgx, eia]
---

## Topics

- watts: Energy of a training run
- factors: The energy equation and the growth of power (main result)
- limits: Power capacity, energy cost and what a figure includes

## Left to other chapters

- training-compute: the operation count and the chip hours
- flops-dollar: money and the definitions of training cost
- bandwidth: why a chip waits for data
- collectives: the communication during which chips wait together
