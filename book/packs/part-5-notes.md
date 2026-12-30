# Part 5 notes

Details that left a chapter-plan and had no other home.

## learned-masks

Line numbers in TinyCLIP at commit `ad981bf`. The chapter cites these files without them.

- `src/open_clip/l0module.py`, lines 150-254: the expected parameter count and the deterministic mask.
- `src/training/train.py`, lines 260-283: the pooled penalty.
- `src/training/train.py`, lines 333-384: at the prune step both towers are sliced once, the gate modules are removed and a new optimiser is built.
