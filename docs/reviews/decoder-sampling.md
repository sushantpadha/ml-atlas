DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Holtzman et al. abstract and section 3, Fan et al. section 5.4, the min-p paper section 3.1.

Checks run: python3 checks/decoder-sampling.py passed, npm run check passed.

Partly checked: a script opened the page in headless Chromium at 390 px (dark) and 1440 px (light) and found no page overflow, equation error or clipped figure label.

Checks not run: npm run browser, left to local testing. It needs Chrome, which this machine lacks. The figure is a table with six columns. It is the widest table so far, so check it at 390 px.

Double-check:

- The author name for the min-p paper (Nguyen et al.) is from general knowledge. The fetched text did not show it.
- The advice on low temperature for extraction and code is common practice without a citation.
- T means distillation temperature on the notation page. This chapter uses it for sampling temperature.
- The example completions for France and "she opened the" are illustrations, not model outputs.
