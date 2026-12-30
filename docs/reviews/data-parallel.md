PASS

Checked: shard-gradient identity and its conditions, ring traffic and timings, the token threshold, 16 bytes per weight (ZeRO section 3), Llama 3 configuration (table 4), DistributedDataParallel behaviour (docstring and constructor in the installed PyTorch 2.15), Goyal et al. (abstract and section 4), Scaling Book data and pipeline sections (main branch, fetched 2026-12-30).

Fixed: weights are sent once at the start; ring factor 7/8 in the traffic; Llama 3 sharding of gradients and the 16-stage reduction; "larger batch stops helping" now points to the critical batch size in sgd; "usual bug" softened to a conditional statement.

Added claims: history (Valiant as cited by Megatron, Goyal), batch, ninth-GPU traffic and discounted threshold, all computed in the check script or cited.

Unverified (minor): no multi-GPU run; thresholds assume peak arithmetic and perfect overlap; the 2.16 documentation URL was not opened.

Where to look: the tokens section. The chapter is a satellite of zero, within 800 to 1,800 words of prose.

Strict review (issue #9, 2026-12-30): moved the figure to the section that defines the method and renamed the GPU count from G to N, as in collectives, ZeRO and FSDP. The notation page now records this use of N.
