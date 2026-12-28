import math
import torch
import torch.nn.functional as F

ref = torch.tensor([0.6, 0.3, 0.1], dtype=torch.double)
r = torch.tensor([0., 1., 2.], dtype=torch.double)
beta = 0.5
pi = (ref.log() + r / beta).softmax(0)
back = beta * (pi / ref).log()
print("policy", pi, "beta log ratio", back, "offset from reward", back - r)
assert [round(v, 2) for v in back.tolist()] == [-1.06, -0.06, 0.94]
torch.testing.assert_close(back - back[0], r - r[0])
assert torch.allclose(back - r, (back - r)[0].expand(3))

loss = lambda dw, dl, b=0.1: math.log(1 + math.exp(-b * (dw - dl)))
rows = [(0, 0), (1, -1), (5, -5), (-5, -15)]
print([(w, l, round(0.1 * (w - l), 1), round(loss(w, l), 3)) for w, l in rows])
assert [round(loss(w, l), 2) for w, l in rows] == [0.69, 0.60, 0.31, 0.31]
print("probability factors", math.exp(5), math.exp(-5))
assert round(math.exp(-5), 4) == 0.0067

# Gradient of the loss against the formula in the chapter.
torch.manual_seed(0)
s = torch.randn(4, dtype=torch.double, requires_grad=True)
lr = torch.randn(4, dtype=torch.double).log_softmax(0)
w, l, b = 1, 3, 0.3
lp = s.log_softmax(0)
z = b * ((lp[w] - lr[w]) - (lp[l] - lr[l]))
g, = torch.autograd.grad(F.softplus(-z), s, retain_graph=True)
diff, = torch.autograd.grad(lp[w] - lp[l], s)
torch.testing.assert_close(g, -(1 - torch.sigmoid(z.detach())) * b * diff)

# Endless noiseless preferences drive DPO to the closed form of the penalised objective.
th = ref.log().clone().requires_grad_(True)
opt = torch.optim.SGD([th], 2.0)
P = torch.sigmoid(r[:, None] - r[None])               # judges follow Bradley-Terry
for _ in range(6000):
    opt.zero_grad(); lp = th.log_softmax(0); q = beta * (lp - ref.log())
    (-(P * F.logsigmoid(q[:, None] - q[None])).sum() / 9).backward(); opt.step()
print("DPO fit", th.softmax(0))
torch.testing.assert_close(th.softmax(0).detach(), pi, atol=1e-3, rtol=0)
