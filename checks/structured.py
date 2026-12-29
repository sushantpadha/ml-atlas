import math
from pathlib import Path

import torch

torch.manual_seed(0)
torch.set_default_dtype(torch.float64)


def ffn(x, w1, b1, w2, b2):
    return torch.relu(x @ w1 + b1) @ w2 + b2


def attention(x, q, k, v, o, heads, xi=None):
    n, d_h = x.shape[0], q.shape[1] // heads
    split = lambda m: (x @ m).reshape(n, heads, d_h).transpose(0, 1)
    out = torch.softmax(split(q) @ split(k).transpose(1, 2) / math.sqrt(d_h), -1) @ split(v)
    if xi is not None:
        out = out * xi[:, None, None]
    return out.transpose(0, 1).reshape(n, heads * d_h) @ o


n, d, f = 5, 8, 12
x = torch.randn(n, d)
w1, b1, w2, b2 = torch.randn(d, f), torch.randn(f), torch.randn(f, d), torch.randn(d)
j = 3
keep = [i for i in range(f) if i != j]
gate = torch.ones(f)
gate[j] = 0
masked = (torch.relu(x @ w1 + b1) * gate) @ w2 + b2
compact = ffn(x, w1[:, keep], b1[keep], w2[keep], b2)
torch.testing.assert_close(masked, compact)
size = lambda *a: sum(t.numel() for t in a)
assert size(w1, b1, w2, b2) - size(w1[:, keep], b1[keep], w2[keep], b2) == 2 * d + 1

heads, d_h, m = 4, 2, 1
q, k, v, o = (torch.randn(d, d) for _ in range(4))
cols = [i for i in range(d) if not m * d_h <= i < (m + 1) * d_h]
xi = torch.ones(heads)
xi[m] = 0
small = attention(x, q[:, cols], k[:, cols], v[:, cols], o[cols], heads - 1)
torch.testing.assert_close(attention(x, q, k, v, o, heads, xi), small)
assert size(q, k, v, o) - size(q[:, cols], k[:, cols], v[:, cols], o[cols]) == 4 * d * d_h

assert 4 * 512 * 64 == 131072 and 131072 / (4 * 512 ** 2) == .125
assert 2 * 512 + 1 == 1025


# Gate derivatives from one backward pass, against finite differences.
gates = torch.ones(heads, requires_grad=True)
score = lambda g: (attention(x, q, k, v, o, heads, g) ** 2).mean()
grad, = torch.autograd.grad(score(gates), gates)
for i in range(heads):
    step = torch.zeros(heads)
    step[i] = 1e-6
    ones = torch.ones(heads)
    torch.testing.assert_close(grad[i], (score(ones + step) - score(ones - step)) / 2e-6, rtol=1e-5, atol=1e-8)
# Table 4 of Michel et al., examples per second before and after cutting half the heads.
for before, after, gain in ((17., 17.3, 1.9), (67.3, 69.1, 2.7), (114., 134., 17.5), (124.7, 146.6, 17.5)):
    assert abs(100 * (after / before - 1) - gain) < .2


def block(x0, y0, wide, tall, cut, vertical, name, dims):
    s = f'<rect x="{x0}" y="{y0}" width="{wide}" height="{tall}" fill="#e8e8e8" stroke="#1a1a1a"/>'
    if vertical:
        s += f'<rect x="{x0 + cut}" y="{y0}" width="14" height="{tall}" fill="#c0562b"/>'
    else:
        s += f'<rect x="{x0}" y="{y0 + cut}" width="{wide}" height="14" fill="#c0562b"/>'
    s += f'<text x="{x0 + wide / 2}" y="{y0 - 8}" text-anchor="middle">{name}</text>'
    s += f'<text x="{x0 + wide / 2}" y="{y0 + tall + 18}" text-anchor="middle">{dims}</text>'
    return s


body = "".join(block(15 + 118 * i, 28, 96, 96, 34, True, name, "512 x 448")
               for i, name in enumerate(("W_Q", "W_K", "W_V")))
body += block(132, 184, 96, 96, 34, False, "W_O", "448 x 512")
body += '<text x="180" y="326" text-anchor="middle">Orange: the 64 columns or rows of one head</text>'
Path("public/figures/structured/cuts.svg").write_text(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 336" font-family="sans-serif" '
    f'font-size="13" fill="#1a1a1a"><rect width="360" height="336" fill="#fff"/>{body}</svg>\n'
)

import torch

d, h, d_h, m = 8, 4, 2, 1
x = torch.randn(5, d)
w_q = torch.randn(d, h * d_h)
keep = torch.ones(h * d_h, dtype=torch.bool)
keep[m * d_h:(m + 1) * d_h] = False
assert (x @ w_q[:, keep]).shape == (5, (h - 1) * d_h)
torch.testing.assert_close(x @ w_q[:, keep], (x @ w_q)[:, keep])
