PASS. Every claim is supported or listed below as unverified.

Checked: fixed-metric identities, both coefficient conventions, cumulative shrinkage, the resting-point condition, the sample and the hidden answers, by hand and in `checks/adamw.py`. AdamW paper pp. 1-9 and 14 (Propositions 2 and 3, Algorithm 2, Figure 2), PyTorch 2.15 `adam.py` and van Laarhoven pp. 1, 4-5 were read.

Fixed: removed the unsupported statement that the effect of AdamW decay "lies in the path that training takes"; the resting-point argument says nothing about a finite run. The normalisation claim now has its condition and a source. Page links added.

Added claims: AdamW's best settings had lower test error than Adam's with the penalty (paper p. 7). Van Laarhoven (2017) analyses the L2 penalty under normalisation, SGD and Adam.

Unverified: Hanson and Pratt (1988) rests on the AdamW paper's attribution. Applying van Laarhoven's effective-step argument to decoupled decay is not proved in a source.

Where to look: `book/chapters/adam.mdx` section `decoupled-decay` repeats most of this chapter and still states the normalisation claim without a source. `<Link id="batchnorm" />` points to a chapter that is not yet written.

Strict review for issue #9 (2026-12-30): read in full against STYLE.md. No claims changed.
