PASS. Redid the ledger, the three crossovers and the ViT-B/32 totals, and compared Table 1 of TinyCLIP with the PDF. The opening now says why weights and MACs separate before counting them. Stated that heads divide the width, tied the long-sequence claim to 6d tokens, and marked as our inference that Table 1 leaves out the token embeddings.

Sources opened: Vaswani et al. (arXiv 1706.03762) sections 3.2.2 and 3.3, TinyCLIP (arXiv 2309.12314) Table 1 p. 6, both from the PDF.

Figure: `macs.svg` is our own, computed by `checks/redundancy.py`. No third-party licence.

Final edit: unslop and technical-writing passes done.

Checks: `checks/redundancy.py` verifies the ledger, crossovers and the ViT-B/32 totals (151.3M weights, 7.4 GMACs). The browser checks passed at 390 and 1440 px in both themes.

Second opinion (Astra, 2026-12-29), checked and corrected: TinyCLIP section 4.1 does say that text embeddings are not counted.

Strict review (issue #9, 2026-12-30): added an abstract, a core statement and a check section, and replaced loose titles with technical ones. Moved the table of methods after the measured example and added a grouped-query question. Status moved from done to reviewed, because the sign-off covered the old text.
