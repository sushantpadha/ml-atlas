import time
import torch

def copy_rate(n, device, repeats=5):
    x = torch.ones(n, device=device)
    y = torch.empty_like(x)
    wait = torch.cuda.synchronize if device == "cuda" else lambda: None
    best = float("inf")
    for _ in range(repeats):
        wait()
        start = time.perf_counter()
        y.copy_(x)
        wait()
        best = min(best, time.perf_counter() - start)
    return 2 * x.nbytes / best / 1e9

print(round(copy_rate(20_000_000, "cpu"), 1), "GB/s")

assert copy_rate(1000, "cpu", 1) > 0
hbm = 5120 / 8 * 2 * 1215e6
assert round(hbm / 1e9) == 1555
l2 = 5120 * 1410e6
assert round(l2 / 1e9) == 7219
assert round(40e9 / 1555e9 * 1e3) == 26
assert round(8e9 / 1555e9 * 1e3, 1) == 5.1
for rate, ms in [(19000, .2), (7219, .6), (3350, 1.2), (1555, 2.6), (300, 13.3), (16, 250)]:
    assert round(4 / rate * 1e3, 1) == ms
assert round(300 / 16) == 19
assert round(3350 / 1555, 1) == 2.2 and round(1555 / 300, 1) == 5.2
assert 96 / 8 * 16 == 192
assert round(750 / 900 * 100) == 83
assert round(1555 / 4) == 389
assert round(19.5e12 / (1555e9 / 4)) == 50
assert round(312e12 / (1555e9 / 2)) == 401
print("ok")
