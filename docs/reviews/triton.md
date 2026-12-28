DRAFTED (needs Astra verification): Tier standard.

Sources opened on 2026-12-29 with a web fetch tool, which returns summaries and short quotes: OpenAI's Triton introduction (July 2021), the Triton tutorials 02 and 03 (current main version), the FlashAttention-4 blog post.

Checks run: python3 checks/triton.py passed, npm run check passed. The script extracts both kernels from the chapter and runs them with TRITON_INTERPRET=1 (Triton 3.9.0). If Triton is missing it skips that part and says so.

Checks not run: npm run browser. It needs Chrome, which this machine lacks.

Untested GPU code: both kernels. They are correct in the CPU interpreter. Nobody has compiled or timed them on a GPU. The chapter says so.

Double-check:

- The check is called triton.py, like the package. It runs the kernels in a fresh process and raises ImportError if torch imports it by mistake. Python may leave checks/__pycache__ behind.
- The samples use a py fence so that the chapter check does not require Triton on every machine. The script reads them from the chapter instead.
- The split of the 8MN + 4M count over the five operations is ours. The tutorial gives 5MN + 2M reads and 3MN + 2M writes, which add up to the same total.
- Time the attention kernel on the laptop with B = 64 and D = 64 and compare with scaled_dot_product_attention.
