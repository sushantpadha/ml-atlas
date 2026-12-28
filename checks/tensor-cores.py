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
# tensor core operations per clock from published peaks (Scaling Book table)
h100 = 989.5e12 / (132 * 4 * 1.83e9)
print("H100 operations per clock and tensor core at 1.83 GHz:", round(h100))
print("ok")
