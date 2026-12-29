from math import isclose

N, d, w = 4096, 64, 2
strip, square = N * d * w, N * N * w
assert round(strip / 1e6, 1) == .5 and round(square / 1e6, 1) == 33.6 and square / strip == 64
reads = [2 * strip, square, square + strip]
writes = [square, square, strip]
assert round(sum(reads) / 1e6, 1) == 68.7 and round(sum(writes) / 1e6, 1) == 67.6
total = sum(reads) + sum(writes)
assert total == w * (4 * N * N + 4 * N * d) and round(total / 1e6) == 136
assert round(4 * square / total * 100) == 98 and round(2 * square / 1e6) == 67
work = 4 * N * N * d
assert round(work / 1e9, 1) == 4.3
math_time, memory_time = work / 312e12, total / 1.555e12
assert round(math_time * 1e6) == 14 and round(memory_time * 1e6) == 88
assert 6 < memory_time / math_time < 6.5
def intensity(N, d):
    return 4 * N * N * d / (2 * (4 * N * N + 4 * N * d))
assert isclose(intensity(N, d), N * d / (2 * (N + d)))
assert abs(intensity(10**7, 64) - 32) < .01 and round(312e12 / 1.555e12) == 201
# fusing the softmax removes two crossings
assert .49 < (total - 2 * square) / total < .51
# FlashAttention, Figure 2, GPT-2 medium setting
assert 75.2 > 66.6 and round(40.3 / 4.4, 1) == 9.2 and round(41.7 / 7.3, 1) == 5.7
assert round(intensity(N, 2 * d)) == 62
assert round(work / 19.5e12 * 1e6) == 220
assert round(2 * memory_time * 1e6) == 175
print("ok")
