import torch

def loss(w):
    return w[0]**2 + 2*w[1]**2

w = torch.tensor([2., 1.], requires_grad=True)
g, = torch.autograd.grad(loss(w), w)
moves = torch.tensor([[-.25, 0.], [-.25, -.25], [-3., -3.]])
print(g, moves @ g)
print(torch.stack([loss(w + step) - loss(w) for step in moves]))

torch.testing.assert_close(g,torch.tensor([4.,4.]))
for step in moves:
    torch.testing.assert_close(loss(w+step)-loss(w),g@step+loss(step))
for direction in torch.eye(2):
    eps=1/128
    central=(loss(w+eps*direction)-loss(w-eps*direction))/(2*eps)
    torch.testing.assert_close(central,g@direction)
for i in range(13):
    step=-i/4*torch.ones(2)
    torch.testing.assert_close(loss(w+step),6+g@step+loss(step))
print("gradient norm",g.norm(),"large step",loss(w-3))
torch.testing.assert_close(moves@g,torch.tensor([-1.,-2.,-24.]))
torch.testing.assert_close(torch.stack([loss(w+v)-loss(w) for v in moves]),torch.tensor([-.9375,-1.8125,3.]))
for step in [torch.tensor([.5, -.5]), torch.tensor([-.25, -.25])]:
    residual = loss(w+step) - loss(w) - g@step
    smaller = loss(w+step/2) - loss(w) - g@(step/2)
    torch.testing.assert_close(smaller, residual / 4)
torch.testing.assert_close(g @ torch.tensor([.5, -.5]), torch.tensor(0.))
torch.testing.assert_close(loss(w + torch.tensor([.5, -.5])) - loss(w), torch.tensor(.75))

import math
# norms at (2,1): decrease per unit length and the Newton step
grad = torch.tensor([4., 4.], dtype=torch.double)
P = torch.diag(torch.tensor([2., 4.], dtype=torch.double))
print("decreases", grad.norm().item(), grad.abs().max().item(), grad.abs().sum().item(), (grad @ P.inverse() @ grad).sqrt().item())
torch.testing.assert_close(-P.inverse() @ grad, torch.tensor([-2., -1.], dtype=torch.double))
def slider(a): return 6 - 8*a + 3*a*a
assert slider(3) == 9 and abs(slider(8/3) - 6) < 1e-12 and slider(4/3) < min(slider(1.3), slider(1.4))
# rescaled parameter: step in y falls by 100
u = torch.tensor(10., requires_grad=True)
du, = torch.autograd.grad(4 + u**2/50, u)
torch.testing.assert_close(du / 10, torch.tensor(.04))
# finite differences of exp at 1
def forward(h): return abs((math.exp(1+h) - math.exp(1))/h - math.e)
print("forward errors", [forward(10.**-k) for k in (5, 8, 10)])
assert forward(1e-5) > forward(1e-8) < forward(1e-10)
one = torch.tensor(1.)
assert torch.exp(one + 1e-8) - torch.exp(one) == 0
# second moment of a random forward gradient
torch.manual_seed(0)
for n in (2, 10):
    v = torch.randn(400_000, n, dtype=torch.double)
    g1 = torch.arange(1., n+1, dtype=torch.double)
    est = (v @ g1)[:, None] * v
    assert (est.mean(0) - g1).abs().max() < .15 * n
    assert abs(est.square().sum(1).mean() / g1.square().sum() / (n+2) - 1) < .03
# corner: autograd at 0
z = torch.zeros((), requires_grad=True)
same = torch.relu(z) - torch.relu(-z)
assert torch.autograd.grad(same, z)[0] == 0
same = torch.relu(z) - torch.relu(-z)
assert torch.autograd.grad(10*z - 9*same, z)[0] == 10
