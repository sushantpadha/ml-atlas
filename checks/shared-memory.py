from math import gcd

def stencil(x, r, g):
    """moving sums, one block of g threads at a time, counting words requested"""
    n, loads = len(x), 0
    y = [0] * n
    for start in range(0, n, g):
        shared = [None] * (g + 2 * r)
        for t in range(g):                        # cooperative load
            for i in range(t, g + 2 * r, g):
                p = start - r + i
                shared[i] = x[p] if 0 <= p < n else 0
                loads += 0 <= p < n
        for t in range(g):                        # after the barrier
            y[start + t] = sum(shared[t:t + 2 * r + 1])
    return y, loads

def passes(stride, banks=32, lanes=32):
    """most distinct words that one warp asks of a single bank"""
    words = [set() for _ in range(banks)]
    for k in range(lanes):
        words[k * stride % banks].add(k * stride)
    return max(map(len, words))

n, r, g = 4096, 8, 256
x = [(7 * i) % 11 for i in range(n)]
y, loads = stencil(x, r, g)
direct = [sum(x[max(i - r, 0):i + r + 1]) for i in range(n)]
assert y == direct

# request counts, ignoring the two ends of the array and then including them
assert (2 * r + 1) * n == 69632 and n // g * (g + 2 * r) == 4352
assert (2 * r + 1) * n / (n // g * (g + 2 * r)) == 16
assert loads == 4352 - 2 * r
assert 4 * (g + 2 * r) == 1088 and g + 2 * r == 272
assert round(17 * 32 / (32 + 16), 2) == 11.33

# bank passes
assert [passes(s) for s in (1, 2, 32, 33)] == [1, 2, 32, 1]
assert all(passes(s) == gcd(s, 32) for s in range(1, 200))
assert passes(0) == 1

# matmul tiles, two square float32 tiles of side T
assert [8 * T * T // 1024 for T in (32, 64, 128)] == [8, 32, 128]
assert round(32 * 33 * 4 - 32 * 32 * 4) == 128
print("ok")
