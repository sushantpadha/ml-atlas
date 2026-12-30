PASS. Verified the SwiGLU equation, example products, parameter budgets and gate/content swap with checks/swiglu.py. Checked GLU variants §§2–4 and Table 1, LLaMA §2.2, and Mistral 7B Table 1 against the extracted papers.

Fixed the comparison scope and metric, distinguished nominal LLaMA width from actual model widths, and qualified the quadratic dependence of the bilinear variant. The Mistral comparison applies the gated parameter formula to the reported dimensions. No remaining factual claims flagged as unverified.

Strict review for issue #9: Credited the gated linear unit to Dauphin et al.; added the exact product identity.
