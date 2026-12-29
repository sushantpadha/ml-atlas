A100 = {"memory": 1.555e12, "vector": 19.5e12, "matrix": 312e12}

def bound(work, moved, unit="vector", chip=A100):
    peak, bandwidth = chip[unit], chip["memory"]
    seconds = max(work / peak, moved / bandwidth)
    limit = "arithmetic" if work / peak > moved / bandwidth else "memory"
    return seconds, work / seconds / 1e12, limit

n = 1e9
print(bound(n, 8 * n))              # double a tensor
print(bound(32 * n, 8 * n))         # 16 multiply-adds per entry
m = 4096
print(bound(2 * m**3, 6 * m * m, "matrix"))   # float16 product

from math import isclose, log2
B, P = 1.555e12, 19.5e12
assert isclose(bound(n, 8 * n)[1], .194375)
assert round(bound(n, 8 * n)[1] / 19.5 * 100) == 1
assert round(bound(32 * n, 8 * n)[1], 1) == 6.2
assert round(bound(8, 1)[1], 1) == 12.4 and bound(8, 1)[2] == "memory"
assert bound(32, 1)[1] == 19.5 and bound(32, 1)[2] == "arithmetic"
assert bound(2 * m**3, 6 * m * m, "matrix")[2] == "arithmetic"
assert round(P / B, 1) == 12.5 and round(312e12 / B) == 201
# repeated multiplication: multiplies only reach half of the FMA peak
k = 9.75e12 / B * 8
assert round(k) == 50 and 32 < k < 64
for w, d in [(1, 100), (50, 1), (12.54, 1)]:
    a, b = w / P, d / B
    assert max(a, b) <= a + b <= 2 * max(a, b)
# halving the operations at intensity 2 leaves the time alone
assert bound(2, 1)[0] == bound(1, 1)[0]
# coordinates in the figure
X = lambda i: round(48 + 324 / 14 * (log2(i) + 4), 1)
Y = lambda t: round(230 - 200 / 13 * (log2(t) + 4), 1)
for i, x, y in [(.125, 71.1, 204.8), (4, 186.9, 127.9), (8, 210, 112.5), (32, 256.3, 102.5)]:
    assert (X(i), Y(bound(i, 1)[1])) == (x, y)
assert (X(P / B), Y(19.5)) == (225.0, 102.5) and (X(312e12 / B), Y(312)) == (317.6, 41.0)
assert Y(1) == 168.5 and Y(10) == 117.4 and Y(100) == 66.2
# opening example: same floor for doubling and the polynomial
assert bound(n, 8 * n)[0] == bound(32 * n, 8 * n)[0] and round(8 * n / B * 1e3, 1) == 5.1
assert round(32 * n / P * 1e3, 1) == 1.6
# tiled float32 product: intensity b/4 for large n, ridge at b = 4P/B
tiled = lambda n, b, word: 2 * n**3 / (word * (2 * n**3 / b + n * n))
assert round(tiled(2**20, 32, 4)) == 8 and round(tiled(2**20, 128, 4)) == 32
assert round(4 * P / B) == 50
# float16 on the matrix units: intensity b/2, ridge near b = 400
assert round(2 * 312e12 / B) == 401
# twice the arithmetic peak, same bandwidth
two = dict(A100, vector=2 * P)
assert [bound(i, 1, chip=two)[1] / bound(i, 1)[1] for i in (.125, 4, 8, 32)] == [1, 1, 1, 2]
print("ok")
