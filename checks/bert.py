import torch

n = 512
chosen = 0.15 * n
counts = [n - chosen, 0.8 * chosen, 0.1 * chosen, 0.1 * chosen]
print("counts", [round(c, 1) for c in counts])
assert [round(c, 1) for c in counts] == [435.2, 61.4, 7.7, 7.7] and round(chosen) == 77

p = torch.tensor([0.6, 0.25])
loss = -p.log()
assert [round(v, 3) for v in loss.tolist()] == [0.511, 1.386]
assert round(loss.mean().item(), 3) == 0.949 and round(loss.sum().item() / 5, 3) == 0.379

assert round(12 * 12 * 768**2 / 1e6, 1) == 84.9 and round(30_000 * 768 / 1e6, 1) == 23.0
assert 1 / 0.15 > 6 and round(1 / 0.15) == 7

# Corruption shares on a large draw.
torch.manual_seed(0)
draw = torch.rand(1_000_000)
kind = torch.rand(1_000_000)
hit = draw < 0.15
shares = [(hit & (kind < 0.8)).float().mean(), (hit & (kind >= 0.8) & (kind < 0.9)).float().mean(), (hit & (kind >= 0.9)).float().mean()]
assert all(abs(s.item() - t) < 0.001 for s, t in zip(shares, [0.12, 0.015, 0.015]))

# Without a causal mask each output reads both sides, so an unmasked token sees itself.
layer = torch.nn.TransformerEncoderLayer(8, 2, 16, 0.0, batch_first=True).eval()
x = torch.randn(1, 5, 8, requires_grad=True)
grad, = torch.autograd.grad(layer(x)[0, 2, 0], x)
assert (grad[0].abs().sum(-1) > 0).all()

# Keep the corruption mix when increasing the target selection rate.
assert round(0.8 * 0.8 * 100) == 64

assert round(100 * 0.15**2) == 2  # both copies of a column hidden
