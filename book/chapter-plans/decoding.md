---
title: "Decoding"
part: 3
tier: standard
status: published
map-parent: gpt
question: "Which text should a language model return, and why can the most probable one be empty?"
essence: "A decoding rule turns a model's next-token probabilities into text one token at a time, and neither taking the likeliest token nor beam search need find the most probable sequence. That sequence is sure to be the best answer when only an exact match counts, and need not be otherwise."
graph-edges:
  needs: [gpt]
research:
  pack: false
  sources: [gnmt, nucleus]
---

## Topics

- loop: Autoregressive decoding
- tree: Sequence scores and beam search
- goal: Decoding objectives (main result)
- cost: Decoding cost and diagnostics

## Left to other chapters

- gpt: sequence likelihood and the measured empty translations
- decoder-sampling: temperature and truncation when the output is drawn at random
- kv-cache: reusing keys and values inside the loop
- softmax: turning scores into probabilities
- search: searching over reasoning steps with a judge
