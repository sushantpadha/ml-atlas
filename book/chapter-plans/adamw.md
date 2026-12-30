---
title: "AdamW"
part: 0
tier: full
status: published
tour: true
map-parent: adam
question: "Why separate weight decay from Adam's gradient update?"
essence: "Under Adam, a squared penalty added to the loss is divided by the same scale as the gradient, so weights with large gradients are decayed less. AdamW instead shrinks the weights outside that ratio, removing the same fraction from every weight of a parameter group at each step."
graph-edges:
  needs: [adam]
  coveredBy: [adam]
  fixes:
    - { to: adam, why: "Decoupling weight decay from the adaptive second-moment scaling prevents decay from weakening on large-gradient weights." }
research:
  pack: false
  sources: [adamw, laarhoven17]
---

## Topics

- introduction: Weight decay under an adaptive step
- penalty: A penalty is preconditioned with the gradient (main result)
- update: The update and two conventions for the coefficient
- rest: Where AdamW comes to rest
- evidence: Evidence and scope

## Left to other chapters

- adam: the two averages and the step that uses them
- ridge: the squared penalty under an exact solver or plain gradient descent
- batchnorm: decay on weights whose length does not change the output
- decay: lowering the learning rate
- warmup: the ramp, which also scales the decay
