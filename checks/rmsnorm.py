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
