DRAFTED (needs Astra verification): Tier standard.

Sources: no pack. CUDA C++ Programming Guide 12.9, saved copy, read on 2026-12-30 (sections 2.3, 3.2, 5.1, synchronisation functions, compute capabilities). The V100 SM count is from Jia et al., table 3.1, as recorded in the roofline pack.

Checks run: python3 checks/cuda-blocks.py passed. It recomputes residency, warp layout and tile traffic, and runs the segment reversal on a CPU in random thread order.

Checks not run: npm run check and npm run browser.

Untested GPU code: the segment reversal kernel. It has not been compiled. The chapter says so.

Double-check:

- The grid-wide barrier deadlock is an argument under the stated model that a resident block leaves only by finishing. The guide states block independence but not this argument.
- Compile the listing.
