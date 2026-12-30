# Part 2 findings

The owner decides on the first two lists.

## Topics the text lacks

None. The topics of the six written chapters come from their headings, and no old plan asked for more.

## Proposed text changes

- `transformer-mlp.mdx:7`: keep the example of two flags, but cut the proof that no affine function computes XOR and link `#/mlp/affine`. `mlp` owns it.
- `initialisation.mdx:152-162`: move the ELU and SELU rows to the table of `activations.mdx`, section `choice`, since their costs appear nowhere else. Then cut the "Use and cost" column and link `#/activations/choice`. Keep the weight variances, which `initialisation` owns.
- `initialisation.mdx:166`: cut the soft threshold of the lasso. `activations` owns it (`activations.mdx:69`).

## Planned chapters to merge or drop

- `bahdanau-attention`: merge it into `seq2seq` and do not drop it. `attention` already has the alignment, the additive score and its cost, and the experiment on sentence length (sections `pronoun`, `use` and `evidence`). The annotations and the decoder update have no other home. The `sameIdea` edge of `attention` then moves to `seq2seq`.
- `lenet`, `vgg` and `inception`: no chapter needs or links them, so they could become sections of `alexnet`.

## Plans outside this part

None. Part-plans of other parts change only because of new `needs`.

## Open doubts

None. The review settled them.

## Faults in cleaning.md

- It is written for written chapters. It does not say how to check the essence of a planned chapter, or to read the passages of written chapters that link to it.
- "Finish" asks for four lists. `part-0.md` also has "Planned chapters to merge or drop" and "Faults in cleaning.md", and a part with planned chapters needs both.
