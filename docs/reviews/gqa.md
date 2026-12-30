PASS. Verified cache and projection counts, linearity of projection averaging, group mapping, and the shape-preserving head-order error with checks/gqa.py. Checked Ainslie et al. (2023), sections 2–3, Table 1 and Figures 2, 4–6, and Mistral 7B section 2 and Table 1.

Separated the dense cache example from Mistral's rolling cache, bounded the mean-pooling result to the tested conversion, and replaced the generation-quality guarantee with the checkpoint's change in head assignment. Added T5-XXL timing and quality results with their measurement conditions. No remaining factual claims flagged as unverified.

Strict review for issue #9: Rewrote the abstract and the motivation for conversion; added a cache budget question.
