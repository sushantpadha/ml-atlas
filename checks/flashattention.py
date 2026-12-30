import torch

def flash(Q, K, V, b, causal=False):
    N, d = Q.shape
    out = torch.empty_like(V)
    for i in range(0, N, b):
        q = Q[i:i+b]
        m = q.new_full((len(q), 1), -torch.inf)
        z, u = torch.zeros_like(m), torch.zeros_like(V[i:i+b])
        for j in range(0, i + b if causal else N, b):
            s = q @ K[j:j+b].T / d**0.5
            if causal and i == j:
                s = s.masked_fill(torch.ones_like(s).triu(1).bool(), -torch.inf)
            new = torch.maximum(m, s.amax(1, keepdim=True))
            w, c = (s - new).exp(), (m - new).exp()
            z = c * z + w.sum(1, keepdim=True)
            u = c * u + w @ V[j:j+b]
            m = new
        out[i:i+b] = u / z
    return out

torch.manual_seed(0)
Q, K, V = torch.randn(3, 256, 16, dtype=torch.double)
plain = torch.nn.functional.scaled_dot_product_attention
for causal in (False, True):
    same = torch.allclose(flash(Q, K, V, 32, causal), plain(Q, K, V, is_causal=causal))
    print(causal, same)

for causal in (False, True):
    for b in (1, 16, 100, 256):
        torch.testing.assert_close(flash(Q, K, V, b, causal), plain(Q, K, V, is_causal=causal))
big = 400 * Q                         # large scores need the running maximum
torch.testing.assert_close(flash(big, K, V, 32), plain(big, K, V))
# without the correction only rows whose maximum rises later are wrong
def broken(Q, K, V, b):
    m, z, u = torch.full((len(Q), 1), -torch.inf).double(), 0, 0
    for k, v in zip(K.split(b), V.split(b)):
        s = Q @ k.T / Q.size(1)**0.5
        m = torch.maximum(m, s.amax(1, keepdim=True))
        w = (s - m).exp(); z = z + w.sum(1, keepdim=True); u = u + w @ v
    return u / z
good = (broken(Q, K, V, 32) - plain(Q, K, V)).abs().amax(1) < 1e-9
first = (Q @ K.T).argmax(1) < 32
assert torch.equal(good, first) and 0 < good.sum() < 256

b, d, N, sms = 128, 64, 4096, 108
work, load = 4 * b * b * d, 2 * b * d * 2
assert load == 32 * 1024 and round(work / 1e6, 1) == 4.2
us = lambda t: round(t * 1e6, 2)
t = us(work / (312e12 / sms)), us(load / (1.555e12 / sms)), us(load / (5120 * 1.41e9 / sms))
assert t == (1.45, 2.28, .49) and round(t[2] / t[0], 1) == .3
assert [round(x * 400 / 3) for x in t] == [193, 304, 65]
assert round(b * (d + 2) * 4 / 1e3) == 34
assert 2 * N * d * 2 == 2**20 and round(N * N * 2 / 1e6) == 34
n = N // b
assert n * n == 1024 and n * (n + 1) // 2 == 528
assert round(75.2 / 66.6 * 100) == 113 and round(41.7 / 7.3, 1) == 5.7 and round(40.3 / 4.4) == 9
assert d * d == 4096 < 192 * 1024 // 2
print("ok")

assert round(2 * 64 * 16 * 1024**2 * 64 / 1e9) == 137
assert round(17024 / 1184) == 14 and 836 == 4 * 209 and round(50.44 / 30.09, 1) == 1.7
