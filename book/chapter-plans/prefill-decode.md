---
title: "Prefill and decode"
part: 7
tier: standard
status: reviewed
map-parent: kv-cache
question: "Why do prompt processing and token generation stress hardware differently?"
essence: "Prefill processes many tokens in parallel. Decode adds tokens one at a time and repeatedly reads cached state."
graph-edges:
  needs: [kv-cache]
  coveredBy: [kv-cache]
  sameIdea:
    - { to: roofline, why: "Prefill sits under the flat compute limit and decode under the slanted memory limit." }
research:
  pack: false
  sources: [palminference, splitwise, h100]
---

## Topics

- two: The two phases of generation
- limits: Arithmetic time and memory time
- share: Consequences for serving

## Old plan, to trim

Compare arithmetic and bandwidth per phase. Continuous-batching schedules requests.
