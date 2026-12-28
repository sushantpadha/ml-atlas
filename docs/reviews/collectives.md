DRAFTED (needs Astra verification): Tier standard.

Sources opened on 2026-12-29: Patarasuk and Yuan (web fetch, short quotes of Lemma 5, section 4.1 and Theorem 1), the Scaling Book GPU chapter on collectives (read from its repository, dated 2026-12-13).

Checks run: python3 checks/collectives.py passed, npm run check passed. The script simulates the ring and compares each state with the table.

Checks not run: npm run browser. It needs Chrome, which this machine lacks. Both tables have four columns. Check them at 390 px.

Untested: no NCCL or multi-process run.

Double-check:

- The all-to-all row counts V as the size of the array spread over all GPUs, as in the Scaling Book. Each GPU then holds V / N and sends nearly all of it.
- The statement that NCCL picks trees for small messages follows the Scaling Book's remarks on tree reductions.
- The 54 ms uses the peak NVLink rate. Measured rates are lower.
