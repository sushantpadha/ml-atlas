DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Schulman et al. equations 1 to 12, algorithm 1 and table 1, Ahmadian et al. on clipping and on the comparison with PPO.

Checks run: python3 checks/ppo.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure has two small plots side by side. Check the labels at 390 px.

Double-check:

- The ratio is written with rho because r is the reward in this part. The PPO paper writes r.
- The figure defines the ratio for a whole response. The implementation in the pseudocode works per token.
- The runaway example uses plain gradient ascent with a step of 0.1 for 400 steps. The numbers 0.99 and 0.41 depend on this choice.
- The scale of the scores in table 1 is described as random policy near zero. The paper shifts and scales so that the random policy gets 0 and the best result 1. Confirm.
- The memory remark says that the critic is often as large as the policy. DeepSeekMath states this for its setting.
- The advice about three numbers to log is experience and has no source.
