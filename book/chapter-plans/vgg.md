---
title: "VGG"
part: 2
tier: short
status: planned
map-parent: alexnet
question: "What did repeated small convolutions buy VGG?"
essence: "VGG makes a convolutional network deep by stacking many small 3 by 3 convolutions in one uniform design. With equal channel counts, such a stack sees as wide a window as one larger filter, with fewer weights and more nonlinearities."
graph-edges:
  needs: [alexnet]
research:
  pack: false
  sources: [d2l]
---

## Topics

- introduction: Depth as the question after AlexNet
- stacks: Stacked small filters against one large filter (main result)
- design: The VGG configurations and their parameter counts
- evidence: Measured error against depth
- limits: The cost of the large layers and the difficulty of more depth

## Left to other chapters

- convolution: receptive fields and parameter counts
- alexnet: the network that it deepened
- inception: parallel filters of several sizes
- initialisation: the weight scale that deep stacks need
- residual: training much deeper stacks
