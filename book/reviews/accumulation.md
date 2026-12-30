PASS. Every remaining claim is derived on the page, checked by script or cited.

Checked: the accumulation identity, weighted unequal split, numbers 2/4/6/8, PyTorch AMP accumulation example (2.16), Tulu 3 Section 4.3.2 (extracted p.19-20), Goyal et al. Section 2.1 (extracted p.2). Script passes.

Fixed: unsupported "matrix units" reason for slowness replaced by a count of multiplications per number read; learning-rate advice and token-averaging trap now cited; Adam answer now states its conditions (no clipping, negligible epsilon); abstract, core statement and headings added.

Added claims: float16 loss-scale handling (PyTorch); total-token-count denominator (script).

Unverified: that small microbatches are slower in wall-clock time is not measured; the page says "can be".

Where to look: book/sources.json needs tulu3 and goyal17 listed under this chapter in graph reading. The tier is "full" but the body is about 1,100 words; no padding added.

Strict review (issue #9, 2026-12-30): one symbol k stood for both microbatches and an output width. The width is now c.
