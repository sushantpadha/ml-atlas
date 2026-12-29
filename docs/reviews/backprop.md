DRAFTED (needs Astra verification): Tier full. Covers the core of `chain` and `checkpointing`.

Written from `.sources/packs/backprop.md`. The finish pass checked against the saved copies: Chen et al. (48 to 7 GB, batch 32, about 30%, the recursion), Baydin et al. table 4, Lillicrap et al. (2.1% against 2.4%), Akrout et al., Tallec and Ollivier, Gruslys et al. Other source claims rest on the pack. The light style review (step 2 of `docs/briefs/write.md`) has not run.

Checks run: `checks/backprop.py` passed, and both chapter samples ran alone through `checks/examples.py`. Not run: `npm run check` and `npm run browser`, so MDX compilation, KaTeX, links and layout are untested. The Werbos table needs a look at 390 px.

Derivations and numbers in the script: the worked graph, paths and finite differences, the overwrite bug, the doubling chain, layer formulas against autograd, multiplication counts, backward-rule constants, the ReLU and log1pexp examples, a Hessian-vector product, segment and recursive checkpointing, convolution and implicit VJPs, gradient-check errors, saved activation tables.

Double-check:

- The adjoint proof uses the loop invariant over the functions G_i and replaces the pack's triangular-system proof, which survives as a remark.
- Timings are not asserted. `--measure` on a loaded laptop CPU (load 4 to 17) gave gradient ratios of 2.7 to 3.2 and checkpointed ratios of about 4, with one outlier at 6.9. The page says so.
- The normalisation VJP is left for `batchnorm`, as `docs/SPINE.md` says.
- `docs/SPINE.md` still lists `chain` under `gradients` too.
- `gradients.mdx` does not yet cover kinks or the choice of probe step, which the SPINE assigns to it, so the chapter does not send readers there for them.
- Not opened: the control-theory originals, Parker, Le Cun, Werbos 1981, Naumann. They are cited through Schmidhuber, Griewank or the 1986 letter.
