---
title: "The roofline model"
part: 6
tier: full
status: reviewed
tour: true
map-parent: arithmetic-intensity
question: "When does moving bytes limit performance more than arithmetic?"
essence: "A kernel that does W operations and moves D bytes, on a machine with peak rate P and bandwidth B, runs at most at min(P, BW/D) operations per second. Which of the two terms is smaller says whether to cut traffic or arithmetic, and a kernel may run far below both."
graph-edges:
  needs: [arithmetic-intensity]
  coveredBy: [profiling]
  sameIdea:
    - { to: simt, why: "Divergence adds a lower ceiling: when issuing arithmetic sets the run time, the reachable peak falls to about the lane efficiency times the peak." }
    - { to: cpu-gpu, why: "Rooflines compare two chips: at any one intensity the ratio of their bounds lies between the ratios of their peaks and of their bandwidths." }
    - { to: throughput, why: "Little's law gives a ceiling of the same shape: throughput rises with concurrency until capacity, as speed rises with intensity until the arithmetic peak." }
research:
  pack: true
  sources: [roofline-paper, brrr, scaling-roofline, ampere]
---

## Topics

- balance: Why operation counts do not predict time
- two: The roofline bound (main result)
- predict: A repeated-multiplication experiment
- use: Choosing the next optimisation
- limits: Several boundaries and other limits

## Left to other chapters

- arithmetic-intensity: counting operations and bytes
- bandwidth: peak and measured rates
- throughput: the requests in flight needed to reach a bandwidth
- gpu-tiled-matmul: the tiled matrix kernel
- profiling: measuring a kernel against the bound
- kv-cache: the bandwidth bound on decoding
- prefill-decode: the bound over a whole prompt or generation pass
