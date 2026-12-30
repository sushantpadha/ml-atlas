PASS: every remaining claim is supported by an opened source or `checks/kv-cache.py`, or is listed below as minor.

Checked: causal invariance and its proof, position and score-entry counts, cache bytes per token, the bandwidth bound and its worked values, Shazeer sections 2.4-2.5, Pope section 2.1, Kwon sections 1 and 4.4, Mistral Table 1 and section 2.

Fixed: Mistral 7B's rolling cache of 4096 tokens was omitted. The unsourced claim about providers and the "usual" bugs were replaced. "Cache outweighs weights" was narrowed.

Added claims: operation counts, the bound R(b) <= b beta / (W + bC) and the fourth question (check script); parameter count 7.24e9 from Table 1 (check script); history from Shazeer, Yu et al. and Pope; vLLM memory shares.

Unverified, minor: that position schemes rescaling with length break invariance and that batch normalisation would (both follow from the proposition's condition, no source); the H100 figures are from the product page, fetched as text; full precision as the default is a recommendation.

Not run: npm run check, npm run browser.

Where to look: section `bandwidth` assumes weights and caches are read once per step from device memory.
