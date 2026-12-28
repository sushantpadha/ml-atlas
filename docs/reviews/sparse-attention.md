DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Child et al. abstract and sections 4.2 and 4.3, Longformer section 3.1, BigBird abstract and sections 2 and 3.4, native sparse attention paper.

Checks run: python3 checks/sparse-attention.py passed, npm run check passed.

Partly checked: a script opened the page in headless Chromium at 390 px (dark) and 1440 px (light) and found no page overflow, equation error or clipped figure label.

Checks not run: npm run browser, left to local testing. It needs Chrome, which this machine lacks. The figure is static and needs a look at 390 px and 1440 px in both themes.

Double-check:

- Our local set has l tokens and the paper's has l + 1. The text says so.
- The proof that the relay token m never lies after i. The case split is short, so read it once with i - j smaller than l.
- BigBird's universal approximation theorem has conditions (continuous functions on a compact domain). The chapter shortens this.
- The author name for native sparse attention (Yuan et al.) is from general knowledge.
