PASS. Checked Schulman equations 1 to 12, Algorithm 1 and Table 1. The paper calls the ratio r. Both clipping slopes, 400 ascent steps and the 21-run normalisation agree. Checked the 390 px plot and distinguished the response example from token PPO. Verified the clipping frequency in Ahmadian section 3.2 and critic size in DeepSeekMath section 4.1.

Strict review (issue #9, 2026-12-30): rewritten to STYLE.md, with TRPO as predecessor and the reason for the minimum. Corrected: the reweighted average is unbiased only for a policy chosen without looking at the batch. Added: the limits of the advantage sum at lambda 0 and 1. Status moved from done to reviewed.

First reading pass (2026-12-31). Checked the conservative policy iteration bound against Schulman et al. (2015), Trust Region Policy Optimization, section 2, and the weighted sum of critic errors against their Generalized Advantage Estimation paper, p. 5. The telescoping argument assumes zero terminal value.
