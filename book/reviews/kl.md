PASS

Checked: the chain rule with zeros of `q` and its term-by-term step, data processing and its equality condition, convexity, Pinsker, the reverse bound, the Gaussian formula, the local quadratic, the four questions and every number (`checks/kl.py` passes, and the page's sample runs on its own and is verbatim in the check). Opened Polyanskiy and Wu (definition 2.1, example 2.2, theorems 2.15 to 2.17, 5.1 and 7.10), Bishop on relative entropy and Kingma and Welling, appendix B.

Fixed: nonnegativity was proved in `cross-entropy` only for finite `H(p)`, while this page uses it on any countable set, so the one-line argument is now stated. The softmax quadratic is marked as leading order. The limits section no longer implies that samples cannot give any estimate of the divergence. The Bishop link now matches `book/sources.json`. The voice already met `docs/style/writing.md`, so there is no rewrite commit.

Added claims: the inequality behind nonnegativity, derived on the page.

Unverified, minor: the Kullback and Leibler 1951 attribution rests on Bishop. The Bishop link returned 403 to `curl`; its text was checked in the local copy. The app build, `npm run check` and the 390 px layout were not run.

Where to look: the paragraph under (1).

Shared entries: none. Sources, the source list and the revision entry are already in the tree.

Strict review for issue #9 (2026-12-30): read in full against STYLE.md. No claims changed.
