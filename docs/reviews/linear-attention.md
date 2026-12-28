DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Katharopoulos et al. abstract and sections 3.2 and 3.3 (equations 3 to 20).

Checks run: python3 checks/linear-attention.py passed, npm run check passed.

Partly checked: a script opened the page in headless Chromium at 390 px (dark) and 1440 px (light) and found no page overflow, equation error or clipped figure label.

Checks not run: npm run browser, left to local testing. It needs Chrome, which this machine lacks. The figure is a table with four columns. Check it at 390 px.

Double-check:

- Single-chapter review requested by docs/WORK.md.
- The sharpness example compares unscaled softmax with elu features on unscaled inputs. With the usual divisor for width 2, softmax would give about 99.8 percent.
- The remark that later designs drop the denominator and use a decay or a norm has no citation.
- The cost ratio counts N^2 (C + M) against 2 N C M and leaves out the feature map and the divisions.
