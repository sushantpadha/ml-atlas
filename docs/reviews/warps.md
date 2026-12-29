DRAFTED (needs Astra verification): Tier full in the graph, written at satellite length.

Sources: the roofline pack (sections 5 and 6). Reopened from saved copies on 2026-12-30: CUDA C++ Programming Guide 12.9 (SIMT architecture, hardware multithreading, compute capability 7.x, multiprocessor level, control flow, synchronisation functions) and the Volta whitepaper, PDF pages 31-33. Jia et al. and Fung et al. are cited as the pack records them and were not reopened.

Checks run: python3 checks/warps.py passed. It simulates the one-scheduler model under both policies and recomputes the mask trace.

Checks not run: npm run check and npm run browser.

Double-check:

- The bound u = min(1, nm/(m+L)) and its proof are ours, for a model without bandwidth limits.
- The pack gives 64 FP32 FMAs per SM per cycle from guide table 7; the flattened saved page does not show the column alignment.
- The two Volta figures are NVIDIA copyright with no open licence. The owner decides whether to keep them.
- The link to the simt chapter points to a page not yet written.
