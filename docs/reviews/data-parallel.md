DRAFTED (needs Astra verification): Tier standard.

Sources opened on 2026-12-29: the Scaling Book GPU chapter (Data Parallelism and Examples, read from its repository, dated 2026-12-13), ZeRO (web fetch, short quotes), the DistributedDataParallel docstring in the installed PyTorch 2.16.

Checks run: python3 checks/data-parallel.py passed, npm run check passed. The script trains three copies with averaged gradients and compares them with one model on the full batch.

Checks not run: npm run browser. It needs Chrome, which this machine lacks.

Untested: no multi-process or multi-GPU run.

Double-check:

- The rule assumes peak rates and perfect overlap with the backward pass. The Scaling Book expects 80 to 85% of peak compute and about 370 GB/s in practice.
- The operation count leaves out attention scores, which add work for long sequences.
- The URL of the PyTorch page follows the pattern of the other 2.16 links. We read the docstring from the package.
