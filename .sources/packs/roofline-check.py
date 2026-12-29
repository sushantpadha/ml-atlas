"""Recompute the numbers tagged [check] in roofline.md. Standard library only.

    python3 -I .sources/packs/roofline-check.py
"""

from itertools import product
from math import ceil, isclose, prod

# 1. anchor: roofline
P, Pm, B = 19.5e12, 312e12, 1.555e12          # A100 40 GB: FLOP/s, FLOP/s, byte/s
att = lambda I, peak=P: min(peak, B * I)
assert round(P / B, 2) == 12.54 and round(Pm / B, 1) == 200.6
assert isclose(att(0.125), 0.194375e12)
assert round(att(4) / 1e12, 2) == 6.22
assert round(9.75e12 / B * 8, 1) == 50.2      # multiplies per 8 moved bytes at the knee
assert round(17.6 / 15, 2) == 1.17            # Opteron X2 ridge from the printed peaks
assert round(78 / 127, 1) == 0.6 and round(42.66 / 16.4, 1) == 2.6   # CAQA p. 382

# 2. throughput
cycles, clock = 375, 1.38e9                   # V100 device memory latency, core clock
L = cycles / clock
Bv = 877e6 * 2 * 4096 / 8                     # 4096-bit HBM2, double data rate
assert round(L * 1e9, 1) == 271.7 and round(Bv / 1e9) == 898
flight = Bv * L
assert round(flight / 1e3) == 244 and round(flight / 4 / 1e3) == 61
assert round(4 / L / 1e6, 1) == 14.7          # MB/s, one 4 byte load at a time
assert round(128 / L / 1e9, 2) == 0.47        # GB/s, one warp, one 128 byte load at a time
eff = lambda n: n / (L + n / Bv)              # one request outstanding
assert round(eff(4096) / 1e9, 1) == 14.8
assert isclose(eff(flight), Bv / 2)
for b, ms, rate in [(1, 2, 500), (32, 3, 32 / 0.003), (256, 8, 32000)]:
    assert isclose(b / (ms / 1e3), rate)
assert 256 / 0.008 / 500 == 64 and 8 / 2 == 4

# 3. cpu-gpu
# CPU and GPU measurements, Lee et al. table 3, in the units of each kernel
table = {"SGEMM": (94, 364), "MC": (0.8, 1.4), "Conv": (1250, 3500), "FFT": (71.4, 213),
         "SAXPY": (16.8, 88.8), "LBM": (85, 426), "Solv": (103, 52), "SpMV": (4.9, 9.1),
         "GJK": (67, 1020), "Sort": (250, 198), "RC": (5, 8.1), "Search": (50, 90),
         "Hist": (1517, 2583), "Bilat": (83, 475)}
ratio = {k: g / c for k, (c, g) in table.items()}
gmean = prod(ratio.values()) ** (1 / len(ratio))
assert round(gmean, 1) == 2.5 and round(ratio["GJK"], 1) == 15.2
assert round(ratio["SAXPY"], 1) == 5.3 and round(ratio["LBM"], 1) == 5.0
assert round(141 / 32, 1) == 4.4              # text of the paper says about 4.7
assert round(311.1 / 102.4, 1) == 3.0 and round(933.1 / 102.4, 1) == 9.1
# one-shot SAXPY with a host link: 12 bytes cross the link and 12 the memory
C, G = 16.8e9, 88.8e9
breakeven = 1 / (1 / C - 1 / G)
assert round(breakeven / 1e9, 1) == 20.7
offload = 12 / G + 12 / 16e9
assert round(offload * 1e9, 3) == 0.885 and round(12 / C * 1e9, 3) == 0.714

assert round((12 / G + 12 / 12e9) * 1e9, 3) == 1.135

# 4. simt
W = 32


def efficiency(k, a, b):
    """k lanes run a instructions, the other W - k run b."""
    issued = (a if k else 0) + (b if k < W else 0)
    return (k * a + (W - k) * b) / (W * issued)


assert all(isclose(efficiency(k, 7, 7), 0.5) for k in range(1, W))
assert efficiency(0, 7, 7) == efficiency(W, 7, 7) == 1
assert round(efficiency(1, 100, 10), 3) == 0.116 and round(efficiency(31, 100, 10), 3) == 0.884
split = lambda p: 1 - p ** W - (1 - p) ** W
assert round(split(0.01), 3) == 0.275 and round(split(0.001), 3) == 0.032
assert round(split(0.1), 3) == 0.966


def expected(p, rare, common):
    """Instructions a warp issues for if (rare) else (common), independent lanes."""
    return rare * (1 - (1 - p) ** W) + common * (1 - p ** W)


assert round(expected(0.01, 100, 10), 1) == 37.5 and 0.01 * 100 + 0.99 * 10 == 10.9
# brute force the same expectation for a 4 lane warp
brute = sum(prod(0.3 if x else 0.7 for x in lanes) * ((100 if any(lanes) else 0) + (10 if not all(lanes) else 0))
            for lanes in product([0, 1], repeat=4))
assert isclose(brute, 100 * (1 - 0.7 ** 4) + 10 * (1 - 0.3 ** 4))
assert [2 ** -m for m in (1, 2, 3)] == [0.5, 0.25, 0.125]
assert ceil(100 / W) == 4 and 100 / (4 * W) == 0.78125

# 5. warps
masks = {
    "A": range(32),
    "B": [t for t in range(32) if t < 4],
    "C": [t for t in range(32) if t >= 4 and t % 2],
    "D": [t for t in range(32) if t >= 4 and not t % 2],
    "E": range(32),
}
counts = [len(m) for m in masks.values()]
assert counts == [32, 4, 14, 14, 32] and sum(counts) / (32 * 5) == 0.6
bits = lambda m: f"0x{sum(1 << t for t in m):08x}"
assert [bits(m) for m in masks.values()] == ["0xffffffff", "0x0000000f", "0xaaaaaaa0", "0x55555550", "0xffffffff"]
# FP32 multiply-add: 64 results per clock per SM, 4 cycle latency
assert 64 / W == 2 and 2 * 4 == 8 and 4 * 4 == 16


def busy(n, m, latency, greedy=True, steps=60000):
    """One scheduler, n warps, each issues m single-cycle instructions then waits `latency`.
    greedy stays on a warp until it stalls; otherwise the scheduler rotates every cycle."""
    ready, left, issued, last = [0] * n, [m] * n, 0, 0
    for t in range(steps):
        for j in range(n):
            i = (last + j + (0 if greedy else 1)) % n
            if ready[i] <= t:
                issued, last = issued + 1, i
                left[i] -= 1
                if not left[i]:
                    ready[i], left[i] = t + 1 + latency, m
                break
    return issued / steps


for n, m in [(1, 25), (8, 25), (16, 25), (16, 10), (39, 10), (40, 10)]:
    assert abs(busy(n, m, 375) - min(1, n * m / (m + 375))) < 0.01, (n, m, busy(n, m, 375))
# rotating every cycle bunches the loads together and does worse with the same warps
assert abs(busy(8, 25, 375, greedy=False) - 8 * 25 / (8 * 25 + 375)) < 0.01
assert round(busy(8, 25, 375, greedy=False), 2) == 0.35 and round(busy(16, 25, 375, greedy=False), 2) == 0.53
assert ceil(1 + 375 / 25) == 16 and ceil(1 + 375 / 10) == 39
assert round(16 * 10 / 385, 3) == 0.416
assert min(64, 65536 // (32 * 32)) == 64 and 65536 // (33 * 256) * 8 == 56
print("ok")
