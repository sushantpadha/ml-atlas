DRAFTED (needs review): Tier full.

Sources opened: CLIP-KD (arXiv 2307.12732v2) pp. 3-5 (Eqs. 4-11, 14-16, 18, Table 1), section 4.1, p. 8 Table 5, p. 13 Tables 6-7. TinyCLIP p. 7, Table 2.

Figures: `scores-and-design.svg`, ours, plotting Table 1 numbers; the design is ours. No paper figure is reproduced.

Final edit: unslop and technical-writing passes done.

Checks: `checks/clip-kd.py` verifies the gains, the unit-vector identity, the KL/CE gradient identity and rotation behaviour.

Double-check:

- Table 1 reports no spread across seeds.
- The Table 5 TinyCLIP runs' inheritance configuration is not stated in the paper.
- The reasons the two papers could disagree are labelled hypotheses.

Source figures:

- `crd-fd.webp`: Yang et al., Figure 1(a,b), https://arxiv.org/abs/2307.12732. arXiv non-exclusive distribution licence (http://arxiv.org/licenses/nonexclusive-distrib/1.0/).
