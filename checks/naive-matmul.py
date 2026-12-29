import torch

def warp_bytes(n, row_lane):
    """32-byte packets fetched by every warp of the threadwise kernel.

    A block is 32 x 32 and a warp is one y with x = 0..31. row_lane=False
    maps x to the column of C, row_lane=True maps x to the row."""
    packets = 0
    for first in range(0, n * n, 32):
        run, across = divmod(first, n)
        cells = [(across + x, run) if row_lane else (run, across + x)
                 for x in range(32)]
        for k in range(n):
            packets += len({(row * n + k) * 4 // 32 for row, col in cells})
            packets += len({(n * n + k * n + col) * 4 // 32 for row, col in cells})
    return 32 * packets

n = 64
for row_lane in (False, True):
    print(row_lane, warp_bytes(n, row_lane) / n**3)

n = 64
assert warp_bytes(n, row_lane=False) == 5 * n**3
assert warp_bytes(n, row_lane=True) == 33 * n**3

def register_tiles(A, B, r):
    """one thread per r x r tile of C, with a count of the words it asks for"""
    n, loads = A.size(0), 0
    C = torch.empty_like(A)
    for i in range(0, n, r):
        for j in range(0, n, r):
            total = A.new_zeros(r, r)
            for k in range(n):
                a, b = A[i:i+r, k], B[k, j:j+r]
                loads += a.numel() + b.numel()
                total += torch.outer(a, b)
            C[i:i+r, j:j+r] = total
    return C, loads

torch.manual_seed(0)
A, D = torch.randn(16, 16, dtype=torch.double), torch.randn(16, 16, dtype=torch.double)
for r in (1, 2, 4):
    C, loads = register_tiles(A, D, r)
    torch.testing.assert_close(C, A @ D)
    assert loads == 2 * 16**3 // r
    print(r, loads)

# numbers on the page: n = 4096 float32 on an A100 (1555 GB/s, 19.5 TFLOPS)
n, beta, peak = 4096, 1.555e12, 19.5e12
assert round(8 * n**3 / 1e9) == 550 and round(8 * n**3 / beta * 1e3) == 354
assert round(5 * n**3 / 1e9) == 344 and round(5 * n**3 / beta * 1e3) == 221
assert round(33 * n**3 / 1e12, 1) == 2.3 and round(33 * n**3 / beta, 2) == 1.46
assert round(2 * n**3 / peak * 1e3) == 7
assert round(2 / 8 * beta / 1e12, 2) == 0.39 and round(2 / 5 * beta / 1e12, 2) == 0.62
assert round(8 * n**3 / 4 / 1e9) == 137 and round(2 * n**3 / beta * 1e3) == 88
assert 32 + 4 * 32 == 160 and 32 * 32 + 32 == 1056 and 1056 / 160 == 6.6
print("ok")
