import torch

torch.manual_seed(0)
model = torch.nn.Sequential(
    torch.nn.Linear(10, 32), torch.nn.LayerNorm(32),
    torch.nn.GELU(), torch.nn.Linear(32, 3)).double()
x, y = torch.randn(32, 10, dtype=torch.double), torch.randint(3, (32,))
loss_of = torch.nn.functional.cross_entropy

def gradient(sizes):
    model.zero_grad()
    for a, b in zip(x.split(sizes), y.split(sizes)):
        (loss_of(model(a), b) * len(a) / len(x)).backward()
    return torch.cat([p.grad.flatten() for p in model.parameters()])

full = gradient([32])
print(torch.allclose(full, gradient([8, 8, 8, 8])))
print(torch.allclose(full, gradient([20, 7, 5])))

assert torch.allclose(full, gradient([8] * 4)) and torch.allclose(full, gradient([20, 7, 5]))
g = [2, 4, 6, 8]
mean = lambda v: sum(v) / len(v)
assert mean(g) == 5 and (mean(g[:2]), mean(g[2:])) == (3, 7) and 3 / 2 + 7 / 2 == 5
assert (mean(g[:3]), mean(g[3:])) == (4, 8) and (4 + 8) / 2 == 6 and .75 * 4 + .25 * 8 == 5
# averaging four times as many independent draws halves the standard deviation
z = torch.randn(20000, 32, dtype=torch.double)
assert abs(z[:, :8].mean(1).std() / z.mean(1).std() - 2) < .05
# batch norm sees the microbatch
bn = torch.nn.BatchNorm1d(4, affine=False, track_running_stats=False).double()
v = torch.randn(32, 4, dtype=torch.double)
assert not torch.allclose(bn(v), torch.cat([bn(p) for p in v.split(8)]))
# a contrastive loss with one pair
s = torch.randn(1, 1, dtype=torch.double, requires_grad=True)
l = loss_of(s, torch.tensor([0])); l.backward()
assert l.item() == 0 and s.grad.item() == 0
print("ok")
