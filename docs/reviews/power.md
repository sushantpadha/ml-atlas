DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Patterson et al. section 2.5 and table 4, the Llama 3.1 405B model card, Llama 3 section 3, Epoch AI page of 11 August 2025, Cottier et al. cost shares, the DGX H100 datasheet and the EIA answer page.

Checks run: python3 checks/power.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure is a three column table with an empty first heading. Check it at 390 px.

Double-check:

- Lab versus estimate. Meta published hours and the rated 700 watts. The 21.6 GWh is our product of the two and an upper estimate for the chips. Meta gives no energy figure.
- The model card says that its power column is adjusted for power usage efficiency and also equals the chip's rated 700 watts. The two statements do not fit together well.
- Energy per operation compares an average power for GPT-3 with a rated power for Llama. The real improvement may be larger than 6.6 times.
- The projection of 4 to 16 gigawatts by 2030 is a forecast published in August 2025.
- The two years for a gigawatt data centre is Epoch AI's estimate of 2.1 years, with a 90 percent interval of 1 to 3.6 years, on its page of 5 November 2026.
- The space heater comparison and the sentence on serving energy have no citation.
