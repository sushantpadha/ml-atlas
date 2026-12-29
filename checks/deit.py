import math
import torch
import torch.nn.functional as F


def ce(logits, c):
    return -logits.log_softmax(0)[c].item()


z_class = torch.tensor([2.0, 1.0, 0.0], dtype=torch.double)
z_dist = torch.tensor([0.5, 2.0, 0.0], dtype=torch.double)
pc, pd = z_class.softmax(0), z_dist.softmax(0)
assert [round(v, 3) for v in pc.tolist()] == [0.665, 0.245, 0.090]
assert [round(v, 3) for v in pd.tolist()] == [0.164, 0.736, 0.100], pd
assert [round(v, 3) for v in (pc + pd).tolist()] == [0.829, 0.981, 0.190], pc + pd
assert (pc + pd).argmax().item() == 1
loss = 0.5 * (ce(z_class, 0) + ce(z_dist, 1))
assert round(ce(z_class, 0), 3) == 0.408 and round(ce(z_dist, 1), 3) == 0.306 and round(loss, 3) == 0.357, loss

# One head with two hard targets has its minimum at one half each.
z = torch.zeros(3, dtype=torch.double, requires_grad=True)
opt = torch.optim.LBFGS([z], lr=0.5, max_iter=500, line_search_fn="strong_wolfe")


def closure():
    opt.zero_grad()
    value = -0.5 * (z.log_softmax(0)[0] + z.log_softmax(0)[1])
    value.backward()
    return value


opt.step(closure)
assert torch.allclose(z.softmax(0)[:2], torch.tensor([0.5, 0.5], dtype=torch.double), atol=1e-3)
assert round(math.log(2), 3) == 0.693

sample = """import torch
import torch.nn.functional as F

B, N, d, C = 2, 4, 16, 3
block = torch.nn.TransformerEncoderLayer(d, 2, 32, dropout=0.0, batch_first=True, norm_first=True)
class_token = torch.randn(1, 1, d, requires_grad=True)
dist_token = torch.randn(1, 1, d, requires_grad=True)
class_head, dist_head = torch.nn.Linear(d, C), torch.nn.Linear(d, C)

patches = torch.randn(B, N, d)                       # embedded patches with positions
x = torch.cat([class_token.expand(B, -1, -1), dist_token.expand(B, -1, -1), patches], 1)
x = block(x)                                         # [B, N + 2, d]
z_class, z_dist = class_head(x[:, 0]), dist_head(x[:, 1])
y = torch.tensor([0, 2])                             # labels
y_teacher = torch.tensor([1, 2])                     # teacher argmax, no gradient
loss = 0.5 * (F.cross_entropy(z_class, y) + F.cross_entropy(z_dist, y_teacher))
loss.backward()
prediction = (z_class.softmax(1) + z_dist.softmax(1)).argmax(1)
print(loss, prediction)"""
exec(sample)


def grads(value):
    params = [class_token, dist_token, class_head.weight, dist_head.weight]
    out = torch.autograd.grad(value, params, allow_unused=True, retain_graph=True)
    return [g is not None and g.abs().sum().item() > 0 for g in out]


x = torch.cat([class_token.expand(B, -1, -1), dist_token.expand(B, -1, -1), patches], 1)
x = block(x)
assert grads(F.cross_entropy(class_head(x[:, 0]), y)) == [True, True, True, False]
assert grads(F.cross_entropy(dist_head(x[:, 1]), y_teacher)) == [True, True, False, True]

print("deit ok")
