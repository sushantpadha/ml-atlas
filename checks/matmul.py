import torch

x = torch.tensor([[1., 2.], [3., 1.], [-1., 2.]])
w = torch.tensor([[2., -1.], [1., 3.]])
y = x @ w
print(y)
print(x @ x.T)

torch.testing.assert_close(y,torch.stack([sum(row[k]*w[k] for k in range(2)) for row in x]))
wrong=x @ w.T
print(wrong)
assert wrong.shape==y.shape and not torch.equal(y,wrong)
for right in [w,x.T]:
    out=x@right
    for i,row in enumerate(x):
        for j,col in enumerate(right.T):
            torch.testing.assert_close(out[i,j],row@col)
batch = torch.stack((x, -x))
torch.testing.assert_close(batch@w,torch.stack([y,-y]))
assert (batch @ batch.transpose(-1,-2)).shape==(2,3,3)
counts = (w.numel(), y.numel(), y.numel() * x.shape[-1], y.numel() * (x.shape[-1] - 1))
assert counts == (4, 6, 12, 6)
print("parameters, outputs, multiplies, additions", counts)
delta = torch.eye(2)
for index in range(2):
    torch.testing.assert_close((x + delta[index]) @ w - y, w[index].expand_as(y))
assert (x[:2] @ x[:2]).shape == (2, 2)
assert not torch.equal(x[:2] @ x[:2], x[:2] @ x[:2].T)
v = torch.tensor([[1., 2., 0.], [-1., 1., 4.]])
torch.testing.assert_close((x @ w) @ v, x @ (w @ v))
torch.testing.assert_close(wrong[1], torch.tensor([5., 6.]))
d, r = 1024, 8
assert (2*d*r, d*d*r + d*d) == (16384, 9437184) and (d*d*r + d*d) // (2*d*r) == 576
d = 4096
print(2*d**2, d**3 + d**2, (d**3 + d**2) / (2*d**2))
angles = torch.arange(50) * 2 * torch.pi / 50
unit = torch.stack([angles.cos(), angles.sin()], 1).double()
table = unit @ unit.T
assert torch.linalg.matrix_rank(table) == 2
assert torch.equal(table.argmax(1), torch.arange(50)) and torch.equal(table.argmax(0), torch.arange(50))
