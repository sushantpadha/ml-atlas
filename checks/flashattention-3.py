import torch

peak = 1979 / 2
assert int(peak) == 989 and round(peak / 312, 1) == 3.2
assert round(740 / peak * 100) == 75
g, e, n = 2, 1, 4
one, two = n * (g + e), n * g + e
assert (one, two) == (12, 9)

def schedule(n, g, e):
    """two teams share one product unit, each does its own softmax"""
    unit, team, end = 0, [0, 0], 0
    for i in range(n):
        start = max(unit, team[i % 2])
        unit = start + g
        team[i % 2] = unit + e
        end = max(end, team[i % 2])
    return end
assert schedule(4, 2, 1) == 9 and schedule(4, 2, 2) == 10 and 4 * 4 == 16
for e2 in (0, .5, 1, 2):
    assert schedule(9, 2, e2) == 9 * 2 + e2
long = schedule(4000, 1, 3) / 4000
assert abs(long - 2) < .01                       # (g + e) / 2 when softmax is longer
# figure: 29 px per unit from x = 18
assert [18 + 29 * t for t in (0, 2, 3, 4, 8, 12)] == [18, 76, 105, 134, 250, 366]

torch.manual_seed(0)
d = 64
Q, K = torch.randn(256, d).double(), torch.randn(256, d).double()
Q[:, 3] *= 100; K[:, 7] *= 100                   # one large feature each
M = torch.linalg.qr(torch.randn(d, d).double())[0]
torch.testing.assert_close((Q @ M) @ (K @ M).T, Q @ K.T)
def q8(x):
    s = x.abs().max() / 127
    return (x / s).round() * s
err = lambda a, b: (q8(a) @ q8(b).T - Q @ K.T).square().mean().sqrt().item()
plain, rotated = err(Q, K), err(Q @ M, K @ M)
print("8-bit error without and with rotation", plain, rotated)
assert rotated < plain / 2
assert not torch.allclose((Q @ M) @ K.T, Q @ K.T)
assert round(2.4e-2 / 9.1e-3, 1) == 2.6
assert round(9.1e-3 / 1.9e-4) == 48                # FP8 against FP16, Table 3
# exponential unit: 16 per clock per SM, 132 SMs, 1.83 GHz; 4 * 128 product operations per score
assert round(16 * 132 * 1.83e9 / 1e12, 1) == 3.9
assert round((4 * 128 / 989) / (1 / 3.9), 1) == 2.0
assert round(650 / peak * 100) == 66

# FP8 e4m3 emulation on the paper's outlier distribution: rotation lowers the error of the output
def e4m3(x):
    scale = x.abs().max() / 448
    a = x.abs() / scale
    step = 2.0 ** (torch.floor(torch.log2(a.clamp(min=2.0 ** -6))) - 3)
    return x.sign() * (a / step).round() * step * scale
d = 128
for seed in range(3):
    torch.manual_seed(seed)
    Q, K, V = (torch.randn(512, d).double() + 10 * torch.randn(512, d).double() * (torch.rand(512, d) < .001)
               for _ in range(3))
    M = torch.linalg.qr(torch.randn(d, d).double())[0]
    att = lambda a, b, v: torch.softmax(a @ b.T / d ** .5, 1) @ v
    rmse = [(att(e4m3(a), e4m3(b), e4m3(V)) - att(Q, K, V)).square().mean().sqrt().item()
            for a, b in ((Q, K), (Q @ M, K @ M))]
    print("e4m3 output error without and with rotation", rmse)
    assert rmse[1] < rmse[0]
print("ok")
