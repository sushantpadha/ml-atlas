from math import isclose

fma = 8 * 4 * 8
assert fma == 256 and 8 * 4 * 2 == 64 and 3 * fma == 768 and 64 + 8 * 8 == 128
clock, sms = 1.41e9, 108
tensor = sms * 4 * 2 * fma * clock
cores = sms * 64 * 2 * clock
assert round(tensor / 1e12) == 312 and round(cores / 1e12, 1) == 19.5
assert 4 * 2 * fma == 2048 and 64 * 2 == 128 and tensor / cores == 16
B = 1.555e12
assert round(312e12 / B) == 201 and round(19.5e12 / B, 1) == 12.5
b = 401
assert b / 2 >= 312e12 / B - .2 and round(2 * b * b * 2 / 1e3) == 643
assert 643 > 192

def linear(N, D, F, word=2):
    return 2 * N * D * F / (word * (N * D + D * F + N * F))
assert abs(linear(201, 10**6, 10**6) - 201) < 1
assert round(1979e12 / 2 / 3.35e12) == 295

def slowdown(f, ratio=16):
    return 1 - f + ratio * f
assert isclose(slowdown(.01), 1.15) and isclose(slowdown(1 / 15), 2)
assert round(100 / 15) == 7
# tensor peak over float32 peak: V100, A100, H100 (dense is half the sparse 1979), B200
assert [round(x) for x in (125 / 15.7, 312 / 19.5, 1979 / 2 / 67, 2300 / 80)] == [8, 16, 15, 29]
# A100 FP16 without tensor cores
assert round(312 / 78) == 4
# perfect overlap hides the other work up to f = 1/17
assert isclose(16 / 17, 1 - 1 / 17) and max(1 - .01, 16 * .01) == .99
# cube of side b: b^3 multiply-adds from 3 b^2 operands
assert 6**3 / (3 * 6**2) == 6 / 3
# linear layer at batch 32 on an A100
assert round(32 * 1.555) == 50 and round(32 * 1.555e12 / 312e12 * 100) == 16
print("ok")
