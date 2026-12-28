DRAFTED (needs Astra verification): Tier standard.

Sources opened on 2026-12-29: the Scaling Book GPU chapter (networking and collectives, read from its repository, dated 2026-12-13), NVIDIA H100 page (web fetch), CUDA Best Practices Guide for PCIe gen 3 (web fetch).

Checks run: python3 checks/interconnects.py passed, npm run check passed.

Checks not run: npm run browser. It needs Chrome, which this machine lacks. The table has four columns. Check it at 390 px.

Hardware specs as of December 2026: H100 SXM, NVLink 4 with 18 links of 25 GB/s per direction, PCIe gen 5, eight 400 Gbit/s network cards per server. Peaks, not measurements.

Double-check:

- The start-up time of 5 microseconds is an assumption for the example.
- The statement that two Kaggle T4s talk over PCIe follows from the T4 datasheet, which lists PCIe gen 3 and no NVLink. Nobody measured the pair.
- The Scaling Book reads 150 and 370 GB/s from its own plots.
