DRAFTED (needs Astra verification): Tier full.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Dosovitskiy et al. sections 1, 3.1 and 3.2 and Table 1, CLIP section 2.4.

Checks run: python3 checks/vit.py passed, npm run check passed.

Partly checked: a script opened the page in headless Chromium at 390 px (dark) and 1440 px (light) and found no page overflow, equation error or clipped figure label.

Checks not run: npm run browser, left to local testing. It needs Chrome, which this machine lacks. The figure is static and needs a look at 390 px and 1440 px in both themes.

Double-check:

- The claim that models trained on ImageNet alone fall behind comparable convolutional networks. Section 1 says a few percentage points below ResNets of comparable size, without strong regularisation. The chapter leaves out that condition.
- "In practice both readouts appear in published models" is general knowledge without a citation.
- The exact count of 86567656 comes from our formula and includes a 1000 class head.
- The figure places shape labels at x = 298 in a 380 wide box. Check for clipping on a phone.
