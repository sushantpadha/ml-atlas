DRAFTED (needs Astra verification): Tier full, written at satellite length as a satellite of `backprop`.

No `chain` pack exists. Written from the SPINE line, the `src/graph.ts` entry, `.sources/packs/backprop.md` and the `backprop` and `gradients` chapters. Opened for this chapter: Baydin et al. (arXiv 1502.05767; p. 11 for dual numbers and Clifford 1873, p. 14 for Wengert 1964) and the PyTorch 2.16 page for `torch.func.jvp`. The light style review (step 2 of `docs/briefs/write.md`) has not run.

Checks run: `checks/chain.py` passed, and the chapter sample ran alone through `checks/examples.py`. Not run: `npm run check` and `npm run browser`, so links and layout are untested. The figure needs a look at 390 px.

Derivations and numbers in the script: the two-layer example, L(t) on both sides of t = 1 and the one-sided slopes 8 and 12, the input-direction answer, the chain rule and tangent rules against autograd, the softmax JVP, the partial-derivative counterexample, the Jacobian size and the ratio 960, the figure's polylines.

Double-check:

- The chain rule proof, in particular the remainder written as the norm of eta times rho(eta).
- Unsourced standard facts: continuity of the partial derivatives near x implies differentiability.
- The counterexample is a textbook function; no source was opened for it.
