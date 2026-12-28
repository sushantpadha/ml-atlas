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
print("ok")
