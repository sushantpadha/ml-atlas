DRAFTED (needs review): Tier full.

Sources opened:

- concrete (arXiv 1712.01312), pp. 4-6: equations 10-13, 16.
- tiny (arXiv 2309.12314), pp. 4-6: equations 4-8, section 4.1, Table 1.
- Commit ad981bf of https://github.com/wkcn/TinyCLIP, MIT licence (Microsoft). Read `l0module.py`, `train.py`, `optimizer.py`, `params.py` (`--l0lr` default -0.02).

Figure: `gate.svg` is our own, computed by `checks/learned-masks.py`. No third-party artwork or licence.

Final edit: unslop and technical-writing passes done.

Checks: `checks/learned-masks.py` and `npm run check` (with temporary shared entries, then reverted) pass. `npm run browser` not run. GPU code: none.

Double-check:

- Code and paper differ: one-sided penalty against signed (p-q), multiplier init 10 against 0.01, mask learning rate 0.02 against 0.01.
- The argument that fixed positive lambda pushes p below q near p=q is our derivation.
- Not in the chapter: in the `hidden` branch the code counts surviving weights without biases but divides by a size that includes them, so p is slightly above 0 with all gates open.
- The TinyCLIP 63.9% against 62.1% comparison is at unequal sizes, as the chapter says.

Source figures:

- `hard-concrete.webp`: Louizos et al., Figure 2, https://arxiv.org/abs/1712.01312. arXiv non-exclusive distribution licence (http://arxiv.org/licenses/nonexclusive-distrib/1.0/).
