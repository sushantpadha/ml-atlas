DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Ainslie et al. abstract, section 2 and the comparisons in section 3, Mistral 7B Table 1.

Checks run: python3 checks/gqa.py passed, npm run check passed.

Partly checked: a script opened the page in headless Chromium at 390 px (dark) and 1440 px (light) and found no page overflow, equation error or clipped figure label.

Checks not run: npm run browser, left to local testing. It needs Chrome, which this machine lacks. The figure is static and needs a look at 390 px and 1440 px in both themes.

Double-check:

- The section numbers for Ainslie et al. (2.2 for conversion, 3 for comparisons). The fetched text gave the content without all numbers.
- The script shows that exactly two of the four heads read the wrong group under the wrong repeat order. The text says half of the queries.
- "A freshly initialised model will train happily with the wrong order" follows from the design, since the grouping is then only a different assignment. It was not trained here.
