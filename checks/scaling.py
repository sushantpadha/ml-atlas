import itertools
import math
import torch

def lookup(q, k, v):
    scores = q @ k.transpose(-2, -1) / math.sqrt(q.size(-1))
    return scores.softmax(-1) @ v

q = torch.tensor([[1., 1.]])
k = torch.tensor([[1., 1.], [1., -1.], [-1., -1.]])
v = torch.tensor([[2.], [1.], [0.]])
print(lookup(q, k, v))

torch.testing.assert_close(lookup(q,k,v), torch.nn.functional.scaled_dot_product_attention(q,k,v))
for d in [2,4,8]:
    sums = torch.tensor(list(itertools.product([-1.,1.],repeat=d))).sum(-1)
    assert sums.var(correction=0).item() == d
for a in [2, math.sqrt(2), 1, 8, 0.125]:
    z = torch.tensor([a,0.,-a],dtype=torch.double,requires_grad=True)
    p = z.softmax(0)
    slope, = torch.autograd.grad(p[0],z)
    torch.testing.assert_close(slope[0],p[0]*(1-p[0]))
    print(a, p.detach().numpy().round(6),slope[0].item())
for d in (1, 2, 4):
    signs = torch.tensor(list(itertools.product([-1., 1.], repeat=3*d)))
    q, a, b = signs.split(d, dim=1)
    gap = (q * (a - b)).sum(-1)
    assert gap.var(correction=0).item() == 2*d

# Equation 1: with unit-variance Gaussian scores about N/e keys share the weight.
torch.manual_seed(0)
n, width, draws = 1024, 64, 400
q = torch.randn(draws, 1, width, dtype=torch.double)
raw = (q * torch.randn(draws, n, width, dtype=torch.double)).sum(-1)
shared = lambda s: (1 / s.softmax(-1).square().sum(-1)).median().item()
scaled, unscaled = shared(raw / width**0.5), shared(raw)
print("keys sharing the weight", scaled, unscaled, n / math.e)
assert abs(scaled / (n / math.e) - 1) < 0.1 and unscaled < 2.5
