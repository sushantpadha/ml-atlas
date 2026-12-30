PASS. Every claim is cited, derived in the text or computed by checks/memory.py, apart from the minor items below.

Checked: A100 sizes (whitepaper Table 4 and section text), 64 warps and 164 KB (compute capability 8.0 table), V100 latencies (Jia et al. Tables 3.1 and 4.1, Figure 3.2), the LRU miss counts, local memory (Best Practices Guide).

Fixed: the caption called every unit but 40 GB binary, while 370 MB and 181 KB are decimal. "Ten times slower" had no support. The L2 quiz answer claimed device speed for every kernel. Local memory is cached, so spilling does not make every access long. The LRU model is now stated.

Added claims: traffic jumps eightfold when the array exceeds the scratch space by one word (check script).

Unverified, minor: the pseudocode is not run and counts no write-back.

Where to look: tier is full but the body is far below 6,000 words and has no history section. No pack exists, so none was added.

Strict review (issue #9, 2026-12-30): renamed clever section titles.
