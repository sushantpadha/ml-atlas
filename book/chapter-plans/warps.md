---
title: "Warps and SMs"
part: 6
tier: full
status: reviewed
tour: true
map-parent: simt
question: "Where do GPU threads actually execute?"
essence: "A streaming multiprocessor keeps many warps of 32 threads on chip and issues from whichever is ready, so one warp's wait is filled by another's work. If each warp issues m one-cycle instructions and then waits L cycles, one scheduler with n warps is busy at most the fraction min(1, nm/(m+L)) of the time."
graph-edges:
  needs: [simt]
  coveredBy: [roofline]
research:
  pack: false
  sources: [cudapg, voltawp, volta-latency, fung07]
---

## Topics

- place: Where the threads of a block live
- reduction: Waiting warps during a reduction
- hide: How many warps hide a wait (main result)
- branch: One warp, two paths
- rejoin: Reconvergence before and after Volta

## Left to other chapters

- simt: how threads are cut into warps, and lane efficiency under divergence
- occupancy: how registers and shared memory limit resident warps
- cuda-kernel: what a kernel launch creates
- synchronisation: barriers, and ordering between the lanes of a warp
- bandwidth: the bytes per second that memory delivers
- profiling: reading warp stalls from a profiler
