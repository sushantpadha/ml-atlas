---
title: "AdamW"
part: 0
tier: full
status: reviewed
tour: true
map-parent: adam
question: "Why separate weight decay from Adam's gradient update?"
essence: "AdamW shrinks parameters outside the adaptive gradient step, so decay does not depend on Adam's per-parameter scaling."
graph-edges:
  needs: [adam]
  coveredBy: [adam]
  fixes:
    - { to: adam, why: "Decoupling weight decay from the adaptive second-moment scaling prevents decay from weakening on large-gradient weights." }
research:
  pack: false
  sources: [mml]
---

## Topics

- introduction: Weight decay under an adaptive step
- penalty: A penalty is preconditioned with the gradient
- update: The update and two conventions for the coefficient
- rest: Where AdamW comes to rest
- evidence: Evidence and scope

## Old plan, to trim

Separate decay from adaptive rescaling. Ridge supplies the ordinary gradient comparison.
