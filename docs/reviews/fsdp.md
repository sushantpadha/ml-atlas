DRAFTED (needs Astra verification): Tier standard.

Sources opened on 2026-12-29: Zhao et al. PyTorch FSDP (web fetch, short quotes), the docstring of torch.distributed.fsdp.fully_shard in the installed PyTorch 2.16.0, Rajbhandari et al. ZeRO, the Scaling Book GPU chapter.

Checks run: python3 checks/fsdp.py passed, npm run check passed. The script simulates the forward timeline and compares one sharded step of a three-layer network with an ordinary step.

Checks not run: npm run browser. It needs Chrome, which this machine lacks.

Untested: the fully_shard sample. It is labelled in the chapter. No multi-GPU run.

Double-check:

- The timeline uses peak arithmetic and full link speed. Real compute is slower, so gathers hide more easily.
- The 1.3 GB of borrowed layers assumes one prefetched layer and one full gradient at a time. Real runs may keep more in flight.
- The percentages divide the paper's rates by the A100 bfloat16 peak of 312 teraflops. The division is mine.
- The paper describes the older FSDP with flattened units. The chapter says how the two cut tensors.
