PASS. Verified the routing and parameter arithmetic, grouped dispatch, capacity example and balancing derivative with checks/moe.py. Checked Mixtral Sections 2 and 5, Switch Transformer Section 2, Shazeer et al. Section 4, and DeepSeekMoE Section 2 and Figure 1.

Fixed top-k slot indexing, qualified active parameter counts and latency, and separated the gradient through probabilities from the effect on logits. The minor approximate DeepSeekMoE active count is inferred from Figure 1 and its comparison with LLaMA 2 7B.

Strict review for issue #9: Added Jacobs et al. (1991), the balancing ablation of Shazeer et al. (table 6), hash routing (Roller et al., table 4) and the overflow of random routing, computed in the check script.
