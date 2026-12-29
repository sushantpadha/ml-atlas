DRAFTED (needs Astra verification): Tier full, written at satellite length from the roofline pack. No light style review was run.

Sources opened on 2026-12-30, from saved copies: CUDA C++ Programming Guide 12.9, Lindholm et al. 2008, Fung et al. 2007 (abstract and results), Hennessy and Patterson 6th edition (text extraction).

Checks run: python3 checks/simt.py passed. npm run check and npm run browser were not run. The CUDA C++ fragment has not been compiled or run, and the page says it has not been run.

Double-check:

- Lane efficiency, the rare-branch probability and the loop example are our computations. The probability assumes independent lanes.
- The eigenvalue figure (82 percent) is quoted from Hennessy and Patterson, section 4.4.
- The Lindholm figure has no open licence. The owner decides.
