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
