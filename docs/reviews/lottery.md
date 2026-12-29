PASS. Compared sections 1 and 2, Figure 2 and Figures 3 and 4 of Frankle and Carbin with the PDF. Recomputed the 21.1% from the two per-layer rates, 20% in the hidden layers and 10% at the output. The metric is now the paper's, the iteration of minimum validation loss, and the repeats are its five trials with three reinitialisations each. The cost is stated as seven training runs on successively sparser networks before the final one. The opening now names what we want, to skip the large network, and separates the surviving positions from their starting values.

Sources opened:

- lottery (arXiv 1803.03635v5), pp. 1-4: sections 1 and 2, Figure 3.

Figure: `fork.svg` is our own schematic, drawn by `checks/lottery.py`. No third-party artwork or licence.

Checks: `checks/lottery.py` and `npm run check` (with temporary shared entries, then reverted) pass. `npm run browser` not run. GPU code: none.

Source figures:

- `tickets.webp`: Frankle and Carbin, Figure 4(a), legend and first two panels, https://arxiv.org/abs/1803.03635. arXiv non-exclusive distribution licence (http://arxiv.org/licenses/nonexclusive-distrib/1.0/).
