PASS

Checked: bubble formula by simulated schedule, accumulated gradients across stages, message size and times, GPipe sections 2.3 and 6 and table 2, Narayanan et al. sections 2.2 and 3, Llama 3 table 4 and section 6.1, PipeDream abstract.

Fixed: bubble threshold limited to GPipe's experiments; full-batch equality now conditional (batch norm); speedups stated with their TPU baseline; "a third" became 30%; Llama 3 configuration cited to the paper and named as FSDP.

Added claims: history, PipeDream-Flush and interleaved schedules, inference split in Llama 3.

Unverified (minor): no multi-GPU run; the ZeRO stage 3 remark rests on the Scaling Book alone; the 7 ms estimate uses peak rate.

Where to look: the memory section. Satellite of zero.

Strict review (issue #9, 2026-12-30): no change to the argument.
