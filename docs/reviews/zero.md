DRAFTED (needs Astra verification): Tier standard.

Sources opened on 2026-12-29: Rajbhandari et al. ZeRO (web fetch, short quotes of the formulas, Figure 1 and the communication analysis), the Scaling Book GPU chapter (Data Parallelism, read from its repository).

Checks run: python3 checks/zero.py passed, npm run check passed. The script reproduces the paper's example and compares a sharded Adam with an unsharded one over ten steps.

Checks not run: npm run browser. It needs Chrome, which this machine lacks.

Untested: no multi-process or multi-GPU run.

Double-check:

- Largest models are computed without activations and are labelled so.
- The 3P volume for stage 3 counts a gather in both passes. Keeping the weights between the passes saves one gather and costs memory.
- The claim that the token limit stays the same assumes that each pass hides its own traffic.
