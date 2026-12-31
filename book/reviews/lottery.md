PASS. Compared sections 1 and 2, Figure 2 and Figures 3 and 4 of Frankle and Carbin with the PDF. Recomputed the 21.1% from the two per-layer rates, 20% in the hidden layers and 10% at the output. The metric is now the paper's, the iteration of minimum validation loss, and the repeats are its five trials with three reinitialisations each. The cost is stated as seven training runs on successively sparser networks before the final one. The opening now names what we want, to skip the large network, and separates the surviving positions from their starting values.

Sources opened:

- lottery (arXiv 1803.03635v5), pp. 1-4: sections 1 and 2, Figure 3.

Figure: `fork.svg` is our own schematic, drawn by `checks/lottery.py`. No third-party artwork or licence.

Checks: `checks/lottery.py`, `npm run check` and `npm run browser` passed on the merged chapters.

Source figures:

- `tickets.webp`: Frankle and Carbin, Figure 4(a), legend and first two panels, https://arxiv.org/abs/1803.03635. arXiv non-exclusive distribution licence (http://arxiv.org/licenses/nonexclusive-distrib/1.0/).

Strict review (issue #9, 2026-12-30): added an abstract, a core statement and a check section, and replaced loose titles with technical ones. Added Frankle et al. (2020), read in section 4.3, for the ImageNet networks in which resetting to initialisation fails, and three questions, since the page had none. Status moved from done to reviewed, because the sign-off covered the old text.

- Replaced `figures/lottery/tickets.webp` with original qualitative SVG `figures/lottery/tickets.svg` (Frankle & Carbin 2018 §2 anchor points: 21.1%, 2.9%, 2.51× faster at 21%; curves clearly labeled as illustrative).
