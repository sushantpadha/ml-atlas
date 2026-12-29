DRAFTED (needs Astra verification): Tier standard.

Sources: no pack. CUDA C++ Programming Guide 12.9, saved copy, read on 2026-12-30 (sections 3.1, 3.2, 3.4, error checking, execution configuration).

Checks run: python3 checks/cuda-kernel.py passed. It tests the grid size and the index bijection for many n and T with shuffled blocks, and the grid-stride example.

Checks not run: npm run check and npm run browser.

Untested GPU code: the saxpy kernel and its launch. They have not been compiled. The chapter says so.

Double-check:

- The overflow remark is our reading of C integer arithmetic.
- Compile the listing and compare with torch.
