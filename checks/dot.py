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
