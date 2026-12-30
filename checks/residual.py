from itertools import combinations
from math import comb, isclose

import torch

depth, epsilon = 100, 0.01
assert round((1 - epsilon) ** depth, 2) == 0.37
assert round((1 + epsilon) ** depth, 2) == 2.70
assert f"{2**-50:.2g}" == "8.9e-16"

for weight, plain, residual in [
    (0.1, 1e-20, 6.7),
    (-0.1, 1e-20, 0.12),
    (-1, 1, 0),
    (1, 1, 1e6),
]:
    assert isclose(weight**20, plain)
    assert isclose((1 + weight) ** 20, residual, rel_tol=0.05)

x0 = torch.tensor([0.6, -0.4], dtype=torch.float64, requires_grad=True)
identity = torch.eye(2, dtype=x0.dtype)
matrices = [
    torch.tensor(rows, dtype=x0.dtype)
    for rows in [[[0.01, -0.02], [0.03, 0.01]], [[0.02, 0], [-0.01, 0.04]], [[0, 0.03], [0.02, -0.01]]]
]
states = [x0]
branches = []
jacobians = []
for matrix in matrices:
    branch = (matrix @ states[-1]).tanh()
    branches.append(branch)
    jacobians.append(torch.diag(1 - branch.square()) @ matrix)
    states.append(states[-1] + branch)

torch.testing.assert_close(states[-1], x0 + torch.stack(branches).sum(dim=0))
output_gradient = torch.tensor([2.0, -1.0], dtype=x0.dtype)
gradients = torch.autograd.grad(states[-1], states, output_gradient)
corrections = [jacobian.T @ gradient for jacobian, gradient in zip(jacobians, gradients[1:])]
for before, after, correction in zip(gradients, gradients[1:], corrections):
    torch.testing.assert_close(before, after + correction)
torch.testing.assert_close(gradients[0], output_gradient + torch.stack(corrections).sum(dim=0))

epsilon = max(torch.linalg.matrix_norm(jacobian, ord=2).item() for jacobian in jacobians)
ratio = (gradients[0].norm() / output_gradient.norm()).item()
assert epsilon < 1
assert (1 - epsilon) ** len(jacobians) <= ratio <= (1 + epsilon) ** len(jacobians)

product = identity
for jacobian in jacobians:
    product = (identity + jacobian) @ product
expansion = torch.zeros_like(identity)
path_count = 0
for length in range(len(jacobians) + 1):
    paths = list(combinations(jacobians, length))
    assert len(paths) == comb(len(jacobians), length)
    path_count += len(paths)
    for path in paths:
        term = identity
        for jacobian in path:
            term = jacobian @ term
        expansion = expansion + term
assert path_count == 2 ** len(jacobians)
torch.testing.assert_close(product, expansion)
torch.testing.assert_close(gradients[0], product.T @ output_gradient)
print("Residual bounds, scalar examples, ordered paths and gradient recurrences passed.")
