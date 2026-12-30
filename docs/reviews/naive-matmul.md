PASS. Verified thread indexing and coalescing against the NVIDIA CUDA guides, the A100 rates against the Ampere whitepaper (pp. 15–16), and the occupancy limits against the Ampere Tuning Guide. The Python check passes for the warp counts, timing model and register tiles.

Fixed the coalescing scope, input-only traffic assumption, register budget, divisibility condition and signed index overflow. The CUDA example remains untested and is labelled as such.

Strict review for issue #9: read against STYLE.md, no changes needed.
