DRAFTED (needs Astra verification): Tier standard.

Sources opened on 2026-12-29: Megatron-LM section 3 (web fetch, short quotes), the Scaling Book GPU chapter (Tensor Parallelism, read from its repository, dated 2026-12-13).

Checks run: python3 checks/tensor-parallel.py passed, npm run check passed. The script compares outputs and all gradients of split and whole layers, for the MLP, for heads and for a vocabulary split.

Checks not run: npm run browser. It needs Chrome, which this machine lacks. The figure is a hand-drawn diagram. Check the label all-reduce on the right edge at 390 px.

Untested: no multi-GPU run.

Double-check:

- The limit of 13 GPUs uses peak rates. The Scaling Book rounds to about 11 and in practice 8.
- The remark on dropout seeds follows Megatron-LM's section on model parallel transformers from general knowledge. The quotes we could open did not include it.
- needs lists collectives and matmul. The section on vocabulary links back to online softmax.
