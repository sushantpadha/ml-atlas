def bytes_in_flight(bandwidth, latency):
    return bandwidth * latency

def one_at_a_time(size, bandwidth, latency):
    return size / (latency + size / bandwidth)

B = 877e6 * 2 * 4096 / 8          # V100 peak, bytes per second
L = 375 / 1.38e9                  # L2 miss, seconds
print(bytes_in_flight(B, L) / 1e3, "KB")
for size in (4, 128, 4096):
    print(size, one_at_a_time(size, B, L) / 1e9, "GB/s")

from math import isclose
# invented batch table
rows = [(1, .002, 500), (32, .003, 10667), (256, .008, 32000)]
for b, t, x in rows:
    assert round(b / t) == x
    assert isclose((b / t) * t, b)          # n = X L
assert rows[2][1] / rows[0][1] == 4 and rows[2][2] / rows[0][2] == 64
assert 1 / .008 == 125 and 32000 / 125 == 256
# Little's law on a finite window that starts and ends empty
jobs = [(0, 3), (1, 2), (4, 9), (5, 6)]     # (arrive, leave)
T = 10
inside = sum(sum(a <= t < d for a, d in jobs) for t in range(T))
A = sum(d - a for a, d in jobs)
assert inside == A and isclose(A / T, (len(jobs) / T) * (A / len(jobs)))
# V100 numbers
assert round(B / 1e9) == 898 and round(L * 1e9) == 272
n = bytes_in_flight(B, L)
assert round(n / 1e3) == 244 and round(n / 4, -3) == 61000
assert isclose(one_at_a_time(n, B, L), B / 2)
assert round(one_at_a_time(4, B, L) / 1e6, 1) == 14.7
assert round(one_at_a_time(128, B, L) / 1e9, 2) == 0.47
assert round(one_at_a_time(4096, B, L) / 1e9, 1) == 14.8
assert round(B / one_at_a_time(128, B, L), -2) == 1900
# fused multiply-add: 64 results per cycle per SM, 4 cycle latency
assert 64 / 32 * 4 == 8
# exercises
assert 200 / 50 == 4 and 2000 * .02 == 40
print("ok")
