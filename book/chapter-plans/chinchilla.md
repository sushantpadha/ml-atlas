---
title: "Chinchilla compute allocation"
part: 7
tier: standard
status: published
map-parent: kaplan-scaling
question: "For a fixed training budget, how large should the model be and how much text should it see?"
essence: "Under a fixed training compute budget and the recipe of Hoffmann and colleagues, loss is lowest when the number of parameters and the number of training tokens both grow roughly as the square root of the compute. This favours smaller models trained on more tokens than earlier practice used, although the best ratio of tokens to parameters depends on the data and the fit."
graph-edges:
  needs: [kaplan-scaling]
  sameIdea:
    - { to: double-descent, why: "Both ask about size against data. One fixes the data and the other fixes the compute." }
    - { to: bias-variance-tradeoff, why: "Two penalties pull in opposite directions and the best size balances them." }
  replaced:
    - { to: kaplan-scaling, why: "Compute-optimal Chinchilla scaling found that tokens should grow roughly proportionally with parameters, revising Kaplan's parameter-heavy rule.", source: chinchilla }
research:
  pack: false
  sources: [chinchilla, chinchillafit, kaplan, llama3, porian, pearce]
---

## Topics

- twins: Chinchilla and Gopher
- methods: Three estimates of the best split
- valley: Compute-optimal size under a fixed budget (main result)
- why: Why the two studies disagreed
- refit: The constant, the data and the cost of use

## Left to other chapters

- kaplan-scaling: the earlier power laws, their allocation and the count of six operations per weight per token
- scaling-after-chinchilla: serving cost and limited data
- training-compute: estimating the compute of a finished run
- emergence: whether loss predicts the score on a task
- bias-variance-tradeoff: the split of test error into bias and variance
