PASS

Checked permutation equivariance, the toy attention outputs, parameter count, sinusoidal offset identity, fixed shift map, period, and plotted paths. The CPU script passed. Cross-checked the learned and computed tables against the source pack and paper extracts.

Fixed the scope of the permutation, causal prefix, patch shuffle, and swap-test claims. Clarified that even the position-position score can lose the offset identity after projection. The rewrite states the already checked slowest period at width 512.

See the shuffle, waves and limits sections in book/chapters/positions.mdx.

Strict review for issue #9: Rewritten. Added the evidence of Haviv et al. on models without position encodings and the one-layer causal claim. The full survey planned in the source pack is still to be written.

## Figures (issue #5, Part 3)

Removed 6 unreferenced `.webp` assets after confirming no live use in `book/chapters/` or `src/`:
`alibi-bias.webp`, `alibi-extrapolation.webp`, `interpolation.webp`, `nope-probe.webp`, `rope-bound.webp`, `tasks.webp`.
