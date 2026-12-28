DRAFTED (needs Astra verification): Tier full.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Schulman et al. equations 1 and 2, Ahmadian et al. on REINFORCE with a baseline and leave-one-out.

Checks run: python3 checks/policy-gradients.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure is a table with three numbers per cell. Check it at 390 px.

Double-check:

- Single-chapter review requested by docs/WORK.md. Please check the step from the sum over responses to the expectation, and the zero mean of the baseline term.
- Verified numerically: the exact gradient by enumeration, by autograd and by sampling, and the token sum for sequences.
- The table uses rewards 11, 10 and 10 with baseline 10.33. The middle column is rounded to one decimal. Its exact average is 0.222, -0.111 and -0.111.
- The spread is the sum of the variances of the three components under the policy.
- The chapter grades a whole response with one reward and leaves out reward-to-go and discounting. The ppo chapter mentions the critic.
- The original REINFORCE paper by Williams (1992) is not cited because we did not open it.
- The needs list includes monte-carlo and gradients. The first is still a stub.
