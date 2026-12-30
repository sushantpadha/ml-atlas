# Part 8 findings

The owner decides on the first two lists.

## Topics the text lacks

None. The plan for `tour` had only front matter and scope lines, and its Topics come from its sections.

## Proposed text changes

None.

## Plans outside this part

None. Affinity, inheritance and stages each own the numbers of their own ablation. `paper` repeats some of them to compare them.

## Faults in cleaning.md

- It says to remove a `needs` the reader can do without. `tools/graph.ts` requires the tour to end at `results`, so every tour chapter must be needed, directly or not, by a chapter on the route. Removing `clip-kd` from `paper` or `decay` from `experiment` fails that check.
- `needs` also sets the tour order. The method does not say to compare the tour before and after.
- It names no home for kept notes when several chapters share a pack under another name, as Part 8 does with `tinyclip.md`. They went there, under `## Notes for <id>`.

## Open doubts

- Two `needs` are kept only for the tour check, though the reader can do without them:
  - `paper` needs `clip-kd`, which also holds `fitnets` in place. The text only quotes one CLIP-KD comparison and links it.
  - `experiment` needs `decay`, which also holds `warmup` in place. The text only says to pair the schedule. Its "decoupled weight decay" is `adamw`.
- Removed `needs`, and why:
  - `experiment` needs `a1`: the text does not use it. A1 says to carry its setup into `results`, so `results` needs it now.
  - `a0` needs `vit`: the block and its order are given in `a0` and `block`. This moves `vit` in the tour from before `a0` to before `clip`.
  - `data` needs `shapes`: the text uses no broadcasting.
- `roofline` in `experiment` and `noise` in `paper` are weak. Each rests on one sentence and on the old plan asking to recap it.
- `paper` is a special case of `clip`. The old reason said TinyCLIP keeps CLIP's contrastive objective, which is false, since the hard loss is off. The reason is rewritten. The kind fits the model better than the chapter.
- `a0` and `shapes` share the idea that a right shape can hide wrong numbers. No `sameIdea` was added, since `a0` does not mention `shapes`.
- The kept notes for `repository` and `results` are page pointers. No sentence of either chapter depends on them.
