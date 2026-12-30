import torch

def tiled(Q, K, V, b):
    N, d = Q.shape
    Y, words = torch.empty_like(Q), 0
    for i in range(0, N, b):
        q, y = Q[i:i+b], torch.zeros_like(Q[i:i+b])
        words += q.numel()
        for j in range(0, N, b):
            k, v = K[j:j+b], V[j:j+b]
            words += k.numel() + v.numel()
            y = y + (q @ k.T) @ v
        Y[i:i+b] = y
        words += y.numel()
    return Y, words

torch.manual_seed(0)
Q, K, V = torch.randn(3, 64, 8, dtype=torch.double)
for b in (4, 8, 16, 64):
    Y, words = tiled(Q, K, V, b)
    torch.testing.assert_close(Y, Q @ K.T @ V)
    assert words == 2 * 64**2 * 8 // b + 2 * 64 * 8
torch.testing.assert_close(Q @ (K.T @ V), Q @ K.T @ V)
N, d, b = 4096, 64, 128
assert N - b == 3968
assert 4 * N * N / (2 * N * N * d / b) == 4 and 2 * d / (d / 2) == 4
space = lambda b: (4 * b * d + b * b) * 2 / 1024
assert space(128) == 96 and space(256) == 256
assert 2 * N * d * 2 / 2**20 == 1
assert 5120 * 1.41e9 / 1.555e12 > 4.6
# traffic of order N^2 d^2 / M with rectangular tiles that fit in M words
for N, d, M in ((4096, 64, 4096), (4096, 64, 65536), (65536, 64, 2**20)):
    bq = M // (8 * d)
    bk = min(bq, d)
    assert 2 * d * (bq + bk) + bq * bk <= M <= N * d
    assert 2 * N * N * d / bq == 16 * N * N * d * d / M
    assert 2 * N * d <= 2 * N * N * d * d / M
# square tiles of side M/(4d) do not fit once M is much larger than d^2
assert (65536 // (4 * 64)) ** 2 == 65536 and 4 * (65536 // (4 * 64)) * 64 + 65536 > 65536
print("ok")
