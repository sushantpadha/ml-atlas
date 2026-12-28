import math
import torch

p = torch.tensor([0.5, 0.25, 0.8])
print(-p.log().sum().item(), -math.log(0.1))
print((-p.log().mean()).exp().item())

ids = torch.tensor([0, 1, 2, 0, 3])
scores = torch.zeros(4, 50257)
loss = torch.nn.functional.cross_entropy(scores, ids[1:])
print(loss.item(), math.log(50257))

assert [round(v, 3) for v in (-p.log()).tolist()] == [0.693, 1.386, 0.223]
assert round(-p.log().sum().item(), 3) == 2.303 and round(-p.log().mean().item(), 3) == 0.768
assert round((-p.log().mean()).exp().item(), 2) == 2.15
assert round(math.log(50257), 1) == 10.8 and abs(loss.item() - math.log(50257)) < 1e-4

# Gradient of the loss with respect to the scores is p minus one-hot.
s = torch.randn(6, dtype=torch.double, requires_grad=True)
torch.nn.functional.cross_entropy(s[None], torch.tensor([2])).backward()
torch.testing.assert_close(s.grad, s.detach().softmax(0) - torch.eye(6, dtype=torch.double)[2])

# One causal pass equals running every prefix alone.
torch.manual_seed(0)
layer = torch.nn.TransformerEncoderLayer(16, 2, 32, 0.0, batch_first=True, norm_first=True).eval()
x = torch.randn(1, 5, 16)
stop = lambda n: ~torch.ones(n, n, dtype=torch.bool).tril()
full = layer(x, src_mask=stop(5))
for n in range(1, 6):
    torch.testing.assert_close(layer(x[:, :n], src_mask=stop(n))[0, -1], full[0, n - 1], atol=1e-5, rtol=1e-4)
x2 = x.clone(); x2[0, 4] += 1
assert torch.allclose(layer(x2, src_mask=stop(5))[0, :4], full[0, :4])

d = 768
blocks, table = 12 * (12 * d * d + 13 * d), 50257 * d
total = blocks + table + 1024 * d + 2 * d
print("GPT-2 small", blocks, table, total)
assert [round(v / 1e6, 1) for v in (blocks, table, total)] == [85.1, 38.6, 124.4]
assert round(0.15 * 1024) == 154
assert round(math.exp(3.0), 1) == 20.1 and round(math.exp(2.3), 1) == 10.0 and round(math.exp(-0.7), 1) == 0.5
