---
title: "Kaplan scaling laws"
part: 7
tier: standard
status: published
map-parent: null
question: "How did early language model studies relate loss to model size, data and compute?"
essence: "Kaplan and colleagues found that a language model's loss follows a power law in model size or in data when the other is plentiful, and in compute when size and data are both chosen well, over the range they measured. Their fits advised spending most extra compute on a larger model, an allocation that Chinchilla later revised."
graph-edges:
  needs: [gpt]
  coveredBy: [chinchilla]
  sameIdea:
    - { to: least-squares, why: "A power law is a straight line after taking logs of both axes, so least squares fits it." }
research:
  pack: false
  sources: [kaplan, gpt3, hestness, henighan]
---

## Topics

- line: Power laws in language model loss
- ten: The three exponents
- split: Allocating a compute budget (main result)
- limits: Where the laws stop

## Left to other chapters

- chinchilla: the compute-optimal split that replaced this one, and why the two studies disagreed
- scaling-after-chinchilla: serving cost and repeated data
- training-compute: estimating the compute of a finished run, and its growth by year
- emergence: whether a smoothly falling loss predicts the score on a task
- least-squares: fitting a straight line by least squares
