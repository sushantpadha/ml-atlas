DRAFTED (needs review): Tier full.

Sources opened:

- prunedheads (arXiv 1905.10650), pp. 1-3 and 6: sections 2.3, 4.1, 4.2.
- tiny (arXiv 2309.12314), p. 4 section 3.2 for the shared embedding mask.
- Commit ad981bf of https://github.com/wkcn/TinyCLIP, MIT licence (Microsoft). Read `src/open_clip/model.py` prune methods and `l0module.py`.

Figure: `cuts.svg` is our own schematic, drawn by `checks/structured.py`. No third-party artwork or licence.

Final edit: unslop and technical-writing passes done.

Checks: `checks/structured.py` and `npm run check` (with temporary shared entries, then reverted) pass. `npm run browser` not run. GPU code: none.

Double-check:

- Equation 2 of Michel et al. lost its absolute-value bars in text extraction. The bars follow their sentence that the absolute value is crucial. Check against the PDF page.
- The remark that the 17.5% speedup is small because attention is only part of the computation is our inference.

Source figures:

- `heads.webp`: Michel et al., Figure 3, https://arxiv.org/abs/1905.10650. arXiv non-exclusive distribution licence (http://arxiv.org/licenses/nonexclusive-distrib/1.0/).
