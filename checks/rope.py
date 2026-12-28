import math
import torch

def rotate(x, position, base=10000.0):
    d = x.shape[-1]
    theta = base ** (-torch.arange(0, d, 2, dtype=x.dtype) / d)
    angle = position[:, None].to(x.dtype) * theta
    a, b = x[..., 0::2], x[..., 1::2]
    return torch.stack((a * angle.cos() - b * angle.sin(), b * angle.cos() + a * angle.sin()), -1).flatten(-2)

R = lambda t: torch.tensor([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]], dtype=torch.double)
step, east = math.radians(30), torch.tensor([1., 0.], dtype=torch.double)
score = lambda m, n, q=east, k=east: ((R(m * step) @ q) @ (R(n * step) @ k)).item()
print("scores", score(3, 1), score(7, 5))
assert math.isclose(score(3, 1), 0.5) and math.isclose(score(7, 5), 0.5)
for px, py, m, cx in [(100, 42, 3, 100), (160.6, 77, 1, 100), (219.4, 147, 7, 280), (219.4, 77, 5, 280)]:
    assert abs(cx + 70 * math.cos(m * step) - px) < 0.1 and abs(112 - 70 * math.sin(m * step) - py) < 0.1

# Key content 30 degrees ahead gives a peak one place back.
ahead = R(step) @ east
row = [score(5, n, east, ahead) for n in range(6)]
assert max(range(6), key=lambda n: row[n]) == 4

torch.manual_seed(0)
torch.testing.assert_close(R(0.3).T, R(-0.3))
torch.testing.assert_close(R(0.3) @ R(1.1), R(1.4))
q, k = torch.randn(6, 8, dtype=torch.double), torch.randn(6, 8, dtype=torch.double)
pos = torch.arange(6)
S = rotate(q, pos) @ rotate(k, pos).T
torch.testing.assert_close(rotate(q, pos + 1000) @ rotate(k, pos + 1000).T, S)
assert not torch.allclose(rotate(q, pos) @ k.T, rotate(q, pos + 1000) @ k.T)
torch.testing.assert_close(rotate(q, pos).norm(dim=1), q.norm(dim=1))

# Direct computation against block matrices, the cosine form and complex numbers.
theta = 10000.0 ** (-torch.arange(0, 8, 2, dtype=torch.double) / 8)
for m in range(6):
    block = torch.block_diag(*[R(m * t.item()) for t in theta])
    torch.testing.assert_close(rotate(q, pos)[m], block @ q[m])
zq, zk = torch.view_as_complex(q.reshape(6, 4, 2)), torch.view_as_complex(k.reshape(6, 4, 2))
m, n = 4, 1
want = (zq[m].abs() * zk[n].abs() * torch.cos((m - n) * theta + zq[m].angle() - zk[n].angle())).sum()
torch.testing.assert_close(S[m, n], want)

# Added positions fail the same shift test.
table = torch.randn(1006, 8, dtype=torch.double)
assert not torch.allclose((q + table[:6]) @ (k + table[:6]).T, (q + table[1000:]) @ (k + table[1000:]).T)

slow = 2 * math.pi * 10000 ** (126 / 128)
print("slowest turn", round(slow))
assert 54_000 < slow < 55_000

# Two pairings agree after reordering the features.
half = torch.cat([torch.arange(0, 8, 2), torch.arange(1, 8, 2)])
x = q[:, half]
a, b = x[:, :4], x[:, 4:]
ang = pos[:, None] * theta
other = torch.cat([a * ang.cos() - b * ang.sin(), b * ang.cos() + a * ang.sin()], -1)
torch.testing.assert_close(other, rotate(q, pos)[:, half])
assert abs(score(3, 0)) < 1e-12 and math.isclose(score(6, 0), -1) and math.isclose(score(12, 0), 1)
