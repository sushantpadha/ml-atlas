DRAFTED (needs review): Tier standard.

Sources opened: MobileCLIP (arXiv 2311.17049v2) p. 3 (section 3.1, Eqs. 1-3), p. 6 (Tables 3-4), Appendix D (teacher choice) and Table 16.

Figures: `two-batches.svg`, ours, computed by `checks/mobileclip.py` with invented 2-D embeddings. No paper figure is reproduced.

Final edit: unslop and technical-writing passes done.

Checks: `checks/mobileclip.py` verifies the time ratios, break-even, byte counts and the two batches.

Double-check:

- The paper's text says 10 and 30 views for DataCompDR-12M and -1B; Table 4c says 30 and 10. The chapter uses Table 4c for the 12.8M storage arithmetic.
- The width 768 for the ViT-L/14 teacher embeddings is the standard value, not read from the paper.
- The 21.1 h run includes online captioning; do not read it as teacher cost alone.

Source figures:

- `reinforced.webp`: Vasu et al., Figure 3, https://arxiv.org/abs/2311.17049. arXiv non-exclusive distribution licence (http://arxiv.org/licenses/nonexclusive-distrib/1.0/).
