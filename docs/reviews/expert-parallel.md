DRAFTED (needs Astra verification): Tier standard.

Sources opened on 2026-12-29: the Scaling Book GPU chapter (Data Parallelism for MoE, Expert Parallelism, AllToAll and Examples, read from its repository, dated 2026-12-13).

Checks run: python3 checks/expert-parallel.py passed, npm run check passed. The script simulates the two exchanges and compares the output with direct evaluation.

Checks not run: npm run browser. It needs Chrome, which this machine lacks.

Untested: no multi-GPU run.

Double-check:

- Only one source backs this chapter. A primary paper such as GShard, Switch Transformers or DeepSeek-V3 should be opened for the claims on balancing. The Part 3 branch already cites Switch and DeepSeekMoE in its chapter on mixture of experts.
- The condition F > C / W (Z - 1) / Z holds inside one server. The Scaling Book treats all-to-all across servers separately, where it is slower.
