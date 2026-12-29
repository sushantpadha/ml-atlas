import torch

torch.manual_seed(0)
x = 3 * torch.randn(2, 5, 8) + 1
for first in (True, False):
    layer = torch.nn.TransformerEncoderLayer(8, 2, 32, 0.0, batch_first=True, norm_first=first)
    for part in (layer.self_attn.out_proj, layer.linear2):
        torch.nn.init.zeros_(part.weight)
        torch.nn.init.zeros_(part.bias)
    print(first, torch.allclose(layer(x), x))
    assert torch.allclose(layer(x), x) == first

norm = lambda v: (v - v.mean()) / v.std(correction=0)
r = lambda v: [round(a, 2) for a in v.tolist()]
row = torch.tensor([3., -1., 3., -1.])
assert row.mean() == 1 and row.std(correction=0) == 2 and r(norm(row)) == [1, -1, 1, -1]
mid = row + torch.tensor([0., 2., 0., 0.])
print("second stop", r(norm(mid)))
assert r(norm(mid)) == [0.9, -0.3, 0.9, -1.51]
assert (mid + torch.tensor([0., 0., -1., 1.])).tolist() == [3, 1, 2, 0]
torch.testing.assert_close(torch.nn.functional.layer_norm(mid, (4,)), norm(mid))

# How much of the first row survives when each stop adds independent unit noise.
d, steps = 200_000, 24
start = torch.randn(d)
pre, post = start.clone(), start.clone()
for step in range(steps):
    pre = pre + torch.randn(d)
    post = norm(post + torch.randn(d))
    if step == 0:
        assert abs((post @ start / start.square().sum()).item() - 0.71) < 0.01
keep = lambda v: (v @ start / start.square().sum()).item()
print("kept", keep(pre), keep(post), "variance", pre.var().item())
assert abs(keep(pre) - 1) < 0.05 and abs(keep(post)) < 0.01 and abs(pre.var().item() - 25) < 0.3
assert 2 ** (-steps / 2) == 1 / 4096

assert round(12 * 12 * 768**2 / 1e6, 1) == 84.9
assert round(96 * 12 * 12288**2 / 1e9, 1) == 173.9
size = lambda w: sum(p.numel() for p in torch.nn.TransformerEncoderLayer(w, 8, 4 * w).parameters())
assert size(512) == 12 * 512**2 + 13 * 512

# Adding a feature-wise constant leaves the bare layer norm Jacobian unchanged.
mean_zero_row = torch.tensor([1., -1., 1., -1.], dtype=torch.float64)
offset_row = mean_zero_row + 100
jacobian = torch.autograd.functional.jacobian(norm, mean_zero_row)
offset_jacobian = torch.autograd.functional.jacobian(norm, offset_row)
torch.testing.assert_close(jacobian, offset_jacobian)
torch.testing.assert_close(
    torch.linalg.matrix_norm(jacobian, ord=2),
    2 / (offset_row - offset_row.mean()).norm(),
)
assert 2 / offset_row.norm() < 0.01

# Row-major vectorisation puts the token map first in each Kronecker product.
tokens, width, heads = 3, 4, 2
table = torch.randn(tokens, width, dtype=torch.float64)
attention = torch.randn(heads, tokens, tokens, dtype=table.dtype).softmax(-1)
values = torch.randn(heads, width, width // heads, dtype=table.dtype)
outputs = torch.randn(heads, width // heads, width, dtype=table.dtype)
features = values @ outputs
linear_map = sum(torch.kron(a, m.T.contiguous()) for a, m in zip(attention, features))
expected = (attention @ table @ features).sum(dim=0)
torch.testing.assert_close(linear_map @ table.flatten(), expected.flatten())
rearranged = linear_map.reshape(tokens, width, tokens, width).permute(0, 2, 1, 3)
assert torch.linalg.matrix_rank(rearranged.reshape(tokens**2, width**2)) == heads
