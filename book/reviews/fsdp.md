PASS. Every remaining claim is supported or listed below as minor and unverified.

Checked: Zhao et al. (sections 1, 3, 4.4, 5, 6, 7.2), the fully_shard docstring and prefetch code in PyTorch 2.15, Scaling Book. python3 checks/fsdp.py passes; it now runs the chapter's sample on two gloo CPU processes and counts collectives (layered, checkpointed, root only).

Fixed: the sample gathered float32 by default and now sets a bfloat16 policy; whole-model wrapping keeps the gathered weights and does not pay extra traffic; 55% and 60% are the paper's own figures; layer order is learned, not known in advance.

Added: stream and prefetch mechanism, hybrid sharding, shared parameters.

Unverified: no GPU or torchrun run. The 1.3 GB and the timeline are estimates at peak rates. npm run check left to the coordinator.

Look at: the check now needs torch.distributed with gloo and starts subprocesses.

Strict review (issue #9, 2026-12-30): no change to the argument.
