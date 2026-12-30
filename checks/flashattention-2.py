def share(b, d, slow=16):
    products = 4 * b * d
    return products / (products + slow * (4 * b + 2 * d))

b, d = 128, 64
assert 4 * b * d == 32768 and 4 * b == 512 and 2 * d == 128
assert 32768 + 16 * 640 == 43008 and round(share(b, d) * 100) == 76
assert round(640 / (32768 + 640) * 100) == 2 and round(1 - share(b, d), 2) == .24
assert round(share(128, 128) * 100) == 84
assert share(256, 64) - share(128, 64) < .03
assert 2 * 32 == 64 and 108 - 64 == 44 and 64 * 16 > 108
assert 8192 // 128 == 64 and 64 * 64 == 4096
assert round(225 / 312 * 100) == 72

# splitting a patch by queries needs no combination between warps, splitting by keys does
import torch
torch.manual_seed(0)
W, V = torch.rand(16, 16).double(), torch.randn(16, 4).double()
by_query = torch.cat([w @ V for w in W.split(4)])
parts = [w @ v for w, v in zip(W.split(4, dim=1), V.split(4))]
torch.testing.assert_close(by_query, W @ V)
torch.testing.assert_close(sum(parts), W @ V)
assert not torch.allclose(parts[0], W @ V)

# dividing after every tile or once at the end gives the same output
s, z1, o1, z2, u = W.split(4, dim=1), 0, 0, 0, 0
for w, v in zip(s, V.split(4)):
    new = z1 + w.sum(1, keepdim=True)
    o1 = (o1 * z1 + w @ v) / new; z1 = new
    z2, u = z2 + w.sum(1, keepdim=True), u + w @ v
torch.testing.assert_close(o1, u / z2)
# Figure 5 of the paper, forward, no causal mask, A100: best bars at widths 64 and 128
assert round(193 / 312 * 100) == 62 and round(227 / 312 * 100) == 73
assert 193 / 312 < share(128, 64) and 227 / 312 < share(128, 128)
assert 64 * 16 == 1024 and round(share(256, 64) * 100) == 78
print("ok")
