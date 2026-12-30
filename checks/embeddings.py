import torch

E = torch.tensor([[0., 1.], [2., 1.], [-1., 0.], [2., 2.]], requires_grad=True)
ids = torch.tensor([0, 1, 2, 0])
X = E[ids]
onehot = torch.nn.functional.one_hot(ids, 4).float()
assert torch.equal(X, onehot @ E)
X.sum().backward()
print(E.grad)

assert E.grad.tolist() == [[2, 2], [1, 1], [1, 1], [0, 0]]
full = torch.tensor([0, 1, 2, 0, 3])
assert E[full].tolist() == [[0, 1], [2, 1], [-1, 0], [0, 1], [2, 2]]
G = torch.randn(5, 2)
grad, = torch.autograd.grad(E[full], E, G)
O = torch.nn.functional.one_hot(full, 4).float()
torch.testing.assert_close(grad, O.T @ G)
torch.testing.assert_close(torch.autograd.grad(E[full].sum(), E)[0], torch.tensor([[2., 2.], [1., 1.], [1., 1.], [1., 1.]]))

# A straight line through ids 1 -> 5 and 3 -> 1 fixes id 2.
w = (1 - 5) / (3 - 1)
b = 5 - w * 1
assert w * 2 + b == 3

cos = torch.cosine_similarity(E[1], E[3], dim=0).item()
print("cosine", round(cos, 4))
assert round(cos, 2) == 0.95

assert 50257 * 768 == 38_597_376
assert 16 * 16 * 3 * 768 == 589_824
layer = torch.nn.Embedding(4, 2, _weight=E.detach().clone())
assert torch.equal(layer(full), E[full])

# Share of the token table in the smallest and largest GPT-2, with the totals of checks/gpt.py.
assert round(100 * 50257 * 768 / 124_439_808) == 31 and round(100 * 50257 * 1600 / 1_557_611_200) == 5
assert round(50257 * 768 / 589_824) == 65

# An invertible change of basis between table and next matrix keeps the output and changes cosines.
S = torch.tensor([[1., 2.], [0., 1.]])
W = torch.randn(2, 3)
torch.testing.assert_close(E.detach() @ S @ (torch.linalg.inv(S) @ W), E.detach() @ W)
assert abs(torch.cosine_similarity(E[1] @ S, E[3] @ S, dim=0).item() - cos) > 0.01
