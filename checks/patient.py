import math
import torch
import torch.nn.functional as F


def H(p, q):
    return -(p * q.log()).sum().item()


left = torch.tensor([0.9, 0.1], dtype=torch.double)     # teacher on the left crop
right = torch.tensor([0.1, 0.9], dtype=torch.double)    # teacher on the right crop
mean = (left + right) / 2
# Independent teacher view: average loss equals loss against the mean target.
q = torch.tensor([0.7, 0.3], dtype=torch.double)
assert math.isclose((H(left, q) + H(right, q)) / 2, H(mean, q))
assert mean.tolist() == [0.5, 0.5]
grid = torch.linspace(0.001, 0.999, 999, dtype=torch.double)
losses = -(mean[0] * grid.log() + mean[1] * (-grid).log1p())
assert abs(grid[losses.argmin()].item() - 0.5) < 1e-6
assert round(H(left, left), 3) == 0.325 and round(H(mean, mean), 3) == 0.693

# Softmax outputs do not blend linearly with the input.
x1, x2 = torch.tensor([4., 0.]), torch.tensor([0., 1.])
assert not torch.allclose(((x1 + x2) / 2).softmax(0), (x1.softmax(0) + x2.softmax(0)) / 2, atol=.05)
# Stored targets for a full schedule of fresh views, two bytes per probability.
probabilities = 1.28e6 * 9600 * 1000
assert round(probabilities / 1e13, 1) == 1.2 and round(2 * probabilities / 1e12) == 25

print("patient ok")
