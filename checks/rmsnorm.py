import torch

def rms(x):
    return x / x.square().mean(-1, keepdim=True).sqrt()

def layer(x):
    return torch.nn.functional.layer_norm(x, x.shape[-1:], eps=0)

rows = torch.tensor([[4., 2., 2., 4.], [40., 20., 20., 40.], [14., 12., 12., 14.]], dtype=torch.double)
print(layer(rows), rms(rows).numpy().round(2))
assert rows[0].mean() == 3 and rows[0].std(correction=0) == 1 and rows[0].square().mean() == 10
torch.testing.assert_close(layer(rows), torch.tensor([[1., -1., -1., 1.]] * 3, dtype=torch.double))
assert rms(rows).numpy().round(2).tolist() == [[1.26, 0.63, 0.63, 1.26]] * 2 + [[1.07, 0.92, 0.92, 1.07]]

x = torch.randn(5, 8, dtype=torch.double)
torch.testing.assert_close(rms(x).norm(dim=-1), torch.full((5,), 8**0.5, dtype=torch.double))
centred = x - x.mean(-1, keepdim=True)
torch.testing.assert_close(rms(centred), layer(x))
torch.testing.assert_close(torch.nn.RMSNorm(8, eps=0, dtype=torch.double)(x), rms(x))
assert rms(torch.zeros(4)).isnan().all()
print(sum(p.numel() for p in torch.nn.RMSNorm(8).parameters()), sum(p.numel() for p in torch.nn.LayerNorm(8).parameters()))
# Prediction prompt.
torch.testing.assert_close(rms(torch.tensor([-4., -2., -2., -4.], dtype=torch.double)), -rms(rows[0]))

# Scaling bias-free queries and keys scales their dot products quadratically.
query = x @ torch.randn(8, 4, dtype=x.dtype)
key = x @ torch.randn(8, 4, dtype=x.dtype)
torch.testing.assert_close((3 * query) @ (3 * key).T, 9 * (query @ key.T))

epsilon = 1e-5
stable = torch.nn.RMSNorm(4, eps=epsilon, dtype=torch.double)
torch.testing.assert_close(stable(torch.zeros_like(rows[0])), torch.zeros_like(rows[0]))
assert not torch.equal(stable(rows[0]), stable(10 * rows[0]))

torch.testing.assert_close(
    x.square().mean(-1),
    x.var(dim=-1, correction=0) + x.mean(-1).square(),
)

# A large common offset: layer norm ignores it, RMSNorm tends to ones.
base = torch.tensor([1., -1., -1., 1.], dtype=torch.double)
for c in (1e2, 1e4):
    row = base + c
    centred = row - row.mean()
    torch.testing.assert_close(centred / centred.pow(2).mean().sqrt(), base)
    assert ((row / row.pow(2).mean().sqrt() - 1).abs() < 1.01 / c).all()
