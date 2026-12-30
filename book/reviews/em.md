PASS. Every remaining claim is supported by an opened source or checks/em.py.

Checked: the four-point trace, table and figure shares, the bound decomposition, the M step, the k-means limit, Bishop sections 9.2.1, 9.2.2, 9.3.2 and 9.4, Singh et al. section 3, Kingma and Welling's treatment of the intractable posterior.

Fixed: ReST-EM fine-tunes from the pretrained weights in every iteration; the more-components claim needs fitted proportions; the variational autoencoder sentence now cites a source; the figure caption says shares are rounded.

Added claims: history, the mixture likelihood, the monotonicity chain, generalised EM, variance and proportion updates, cost, the saddle at equal means (checked), label swapping, the two-coin question (checked).

Unverified: Dempster, Laird and Rubin was not opened and is credited as Bishop cites it. The mixture-of-experts sentence compares two softmax mixtures and relies on the moe chapter.

Where to look: the birds scene was replaced by two named components, so the em prediction prompt in book/exercises/em.yaml needs matching wording. npm run check and the browser were not run.

Strict review for issue #9 (2026-12-30): read in full against STYLE.md. No claims changed.
