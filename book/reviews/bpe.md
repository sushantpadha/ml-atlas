PASS — merge counts, sizes, replay and the prediction example passed the Python check.

Checked the compression provenance and weighted pair selection against Sennrich et al., section 3.2, and byte coverage against GPT-2, section 2.2. The example uses the source's word types and its own frequencies.

Fixed the stopping rule, base-alphabet assumption and interpretation of the boundary mark. Added a checked overlapping-pair case. See the merge and replay sections.

Strict review for issue #9: Rewritten and given an abstract.
