import torch

q = torch.tensor([1., 0.])
keys = torch.tensor([[1., 0.], [1.2, 1.6], [-.6, .8]])
lengths = keys.norm(dim=1)
assert (lengths > 0).all() and q.norm() > 0
raw = keys @ q
cosine = raw / (lengths * q.norm())
print(raw, cosine)

torch.testing.assert_close(raw, torch.tensor([1.,1.2,-.6]))
torch.testing.assert_close(cosine, torch.tensor([1.,.6,-.6]))
unit = keys / lengths[:,None]
torch.testing.assert_close(((unit-q)**2).sum(1),2-2*cosine)
assert raw.argmax()==1 and cosine.argmax()==0
assert not torch.isfinite(torch.zeros(2) @ q / torch.zeros(2).norm())
for step in range(5,26):
    v=unit[1]*step/10
    torch.testing.assert_close(q@v,torch.tensor(.06*step))
    torch.testing.assert_close(q@v/v.norm(),torch.tensor(.6))
print(1/.6, (unit-q).square().sum(1))

# random directions: cosine has mean 0 and mean square 1/d
torch.manual_seed(0)
for d in (2, 512):
    u = torch.nn.functional.normalize(torch.randn(200_000 if d == 2 else 20_000, d), dim=1)
    assert abs(u[:, 0].mean()) < .01
    assert abs(u[:, 0].square().mean() * d - 1) < .05
print(2 ** -.5, 512 ** -.5, .3 * 512 ** .5)
# one more coordinate turns the largest dot product into the nearest neighbour
scaled = keys / lengths.max()
lifted = torch.cat([scaled, (1 - scaled.square().sum(1, keepdim=True)).clamp(min=0).sqrt()], 1)
target = torch.cat([q, torch.zeros(1)])
torch.testing.assert_close(lifted.norm(dim=1), torch.ones(3))
assert (lifted - target).norm(dim=1).argmin() == raw.argmax() == 1
# rescaling one coordinate changes a cosine and no score
cos = torch.nn.functional.cosine_similarity
b1, b2, D = torch.tensor([1., 0.]), torch.tensor([1., 1.]), torch.tensor([1., .1])
print(cos(b1, b2, dim=0), cos(b1 / D, b2 / D, dim=0))
a = torch.randn(2)
torch.testing.assert_close((D * a) @ (b2 / D), a @ b2)
