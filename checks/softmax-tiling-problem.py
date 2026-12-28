import math
import torch

s = torch.tensor([3., 1., 5., 0.], dtype=torch.double)
true, local = s.softmax(0), torch.cat([p.softmax(0) for p in s.split(2)])
print((100 * local).tolist(), (100 * true).tolist())
assert [round(x, 1) for x in (100 * local).tolist()] == [88.1, 11.9, 99.3, .7]
assert [round(x, 1) for x in (100 * true).tolist()] == [11.7, 1.6, 86.2, .6]
assert abs(local.sum() - 2) < 1e-12
Z = s.exp().view(2, 2).sum(1)
assert [round(z, 1) for z in Z.tolist()] == [22.8, 149.4] and round(Z.sum().item(), 1) == 172.2
assert round((Z[0] / Z.sum()).item() * 100) == 13
torch.testing.assert_close(local * (Z / Z.sum()).repeat_interleave(2), true)
torch.testing.assert_close(local[0] / local[1], true[0] / true[1])
v = torch.randn(4, 3, dtype=torch.double)
assert not torch.allclose((local @ v) / 2, true @ v)
# raw sums are right until the exponential overflows
torch.testing.assert_close((s.exp() @ v) / s.exp().sum(), true @ v)
assert torch.isinf(torch.tensor(89.).exp()) and not torch.isinf(torch.tensor(88.).exp())
assert torch.isinf(torch.tensor(math.exp(12)).to(torch.float16)) and math.exp(11) < 65504
# two passes: first product twice, second once
assert (2 + 2 + 2) / (2 + 2) == 1.5
assert 2 * 4096 * 64 * 2 == 2**20
print("ok")
