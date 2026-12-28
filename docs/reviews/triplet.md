DRAFTED (needs review): Tier standard.

Sources opened: FaceNet (arXiv 1503.03832) pp. 3-4, sections 3.1-3.2 and equations 1-4, read from the PDF.

Figure: `hinge.svg` is our own, computed by `checks/triplet.py`.

Final edit: unslop and technical-writing passes done. Corrected the triplet count to quadratic for a bounded number of photos per identity.

Checks: `checks/triplet.py` and `npm run check` pass. No browser pass.

Double-check:

- FaceNet words the collapse as f(x) = 0, which unit-normalised outputs cannot equal exactly. We report the wording.
- Overlaps with `metric-learning`, which also introduces the hinge and FaceNet.
