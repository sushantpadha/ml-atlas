DRAFTED (needs Astra verification): Tier standard.

Sources opened on 2026-12-29: GPipe (web fetch, short quotes of the bubble, memory and Table 2), the Scaling Book GPU chapter (Pipeline Parallelism and Examples, read from its repository, dated 2026-12-13).

Checks run: python3 checks/pipeline-parallel.py passed, npm run check passed. The script simulates the schedule and compares accumulated gradients of a staged network with the full batch.

Checks not run: npm run browser. It needs Chrome, which this machine lacks. The figure is generated from the schedule, with 11 columns and small digits. Check it at 390 px.

Untested: no multi-GPU run.

Double-check:

- GPipe's speedups are normalised to two devices with one microbatch, on TPUs. The chapter compares 6.3 and 3.5 (3.48 in the table).
- The factor of sixteen compares four sends per layer with two per stage of eight layers.
- The second schedule in the memory section describes one forward, one backward scheduling without naming a paper.
- The compute estimate of 7 ms uses the peak rate and two operations per weight and token.
