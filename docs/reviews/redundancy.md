DRAFTED (needs review): Tier full.

Sources opened: Vaswani et al. (arXiv 1706.03762) sections 3.2.2 and 3.3, TinyCLIP (arXiv 2309.12314) Table 1 p. 6, both from the PDF.

Figure: `macs.svg` is our own, computed by `checks/redundancy.py`. No third-party licence.

Final edit: unslop and technical-writing passes done.

Checks: `checks/redundancy.py` verifies the ledger, crossovers and the ViT-B/32 totals (151.3M weights, 7.4 GMACs). No browser pass.

Double-check: that Table 1's "38M" text count omits the token table is our inference from the arithmetic, not stated by the paper.
