import torch

def attend(scores, values, tile):
    m = scores.new_tensor(-torch.inf)
    z = scores.new_zeros(())
    u = values.new_zeros(values.size(1))
    for x, v in zip(scores.split(tile), values.split(tile)):
        new = torch.maximum(m, x.max())
        scale = (m - new).exp()
        w = (x - new).exp()
        z = scale * z + w.sum()
        u = scale * u + w @ v
        m = new
    return u / z

scores = torch.tensor([2., 1., 4.])
values = torch.tensor([[3., 1.], [0., 1.], [6., 1.]])
print(attend(scores, values, 2))

for n in (1,2,3):
    x=scores[:n]
    mass=(x-x.max()).exp()
    print(n,mass,mass.sum(),mass@values[:n],x.softmax(0))
print("wrong last weight",1/(2+torch.exp(torch.tensor(-1.))))
torch.manual_seed(7)
for inputs in [scores,[1000.,1000.,-1000.],[-1000.,-900.,-1001.],torch.randn(17)]:
    x=torch.as_tensor(inputs,dtype=torch.double).requires_grad_()
    v=torch.randn(x.numel(),5,dtype=torch.double,requires_grad=True)
    expected=x.softmax(0)@v
    grad=torch.autograd.grad(expected.sum(),(x,v))
    for tile in [1,2,3,5,17]:
        y=attend(x,v,tile)
        torch.testing.assert_close(y,expected)
        torch.testing.assert_close(torch.autograd.grad(y.sum(),(x,v)),grad)
late_low = torch.tensor([2., 1., 0.])
print((late_low - 2).exp().sum())
torch.testing.assert_close(attend(late_low, values, 2), late_low.softmax(0) @ values)
torch.testing.assert_close(attend(scores, values, 2)[1], torch.tensor(1.))

# merging two summaries is associative and gives the state of the union
def merge(a, b):
    m = torch.maximum(a[0], b[0])
    return m, a[1] * (a[0] - m).exp() + b[1] * (b[0] - m).exp()

x = 50 * torch.randn(3, 6, dtype=torch.double)
a, b, c = [(r.max(), (r - r.max()).exp().sum()) for r in x]
for got in (merge(merge(a, b), c), merge(a, merge(b, c)), merge(merge(c, a), b)):
    torch.testing.assert_close(got[0], x.max())
    torch.testing.assert_close(got[1], (x - x.max()).exp().sum())
    torch.testing.assert_close(got[0] + got[1].log(), x.flatten().logsumexp(0))
