PASS. Every remaining claim is supported or listed below as minor and unverified.

Checked: ZeRO paper (sections 3, 5, 7, 10, figure 1, table 2), Xu et al. 2020 (abstract), Li et al. 2014 (server partitions and user-defined updates). python3 checks/zero.py passes.

Fixed: replicas are identical only after the all-reduce; results agree up to summation order; equal traffic is distinguished from equal time (the stage 1 all-gather follows the update).

Added: history, the coordinate-wise condition with its argument, the momentum example, the stage 3 schedule, the paper's measurements. The body went from about 600 to about 1900 words to meet the standard tier.

Unverified: no multi-process run. The remark about when the stage 1 all-gather can be hidden is our reasoning. npm run check left to the coordinator.

Look at: book/chapter-plans/zero.md plans zero as an anchor covering collectives, tensor and pipeline parallelism ("Distributed training and ZeRO"). This review kept the chapter on ZeRO and did not write that survey.

Strict review (issue #9, 2026-12-30): replaced a question that repeated the text with one that applies the memory formulas. The script checks it.
