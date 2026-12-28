DRAFTED (needs Astra verification): Tier full.

Sources opened on 2026-12-29: Williams, Waterman and Patterson technical report and Horace He's article (web fetch, short quotes), the Scaling Book roofline chapter (read in full from its repository), NVIDIA A100 whitepaper (web fetch).

Checks run: python3 checks/roofline.py passed, npm run check passed. The figure coordinates are computed in the script.

Checks not run: npm run browser. It needs Chrome, which this machine lacks. Look at the labels Tiles of 32 and Tiles of 128, which sit close to the roof.

Double-check:

- The knee at about 50 multiplications uses the 9.75 TFLOPS that Horace He gives for multiplications alone and our 1555 GB/s. He uses 1.5 TB/s.
- The year 2022 for the article comes from general knowledge. The page text returned to us had no date.
- The upper time bound assumes that each part alone runs at its peak rate.
