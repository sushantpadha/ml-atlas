import math
import torch
import torch.nn.functional as F

pair = torch.tensor([-1.2, -3.4]).softmax(0)
print("P(A)", pair)
assert round(pair[0].item(), 2) == 0.90
gap = lambda p: math.log(p / (1 - p))
print("gaps", {p: round(gap(p), 2) for p in (0.6, 0.9, 0.99)})
assert [round(gap(p), 2) for p in (0.6, 0.9, 0.99)] == [0.41, 2.20, 4.60]

def fit(p):
    z = torch.zeros((), requires_grad=True); opt = torch.optim.SGD([z], 1.0)
    for _ in range(3000):
        opt.zero_grad(); (-(p * F.logsigmoid(z) + (1 - p) * F.logsigmoid(-z))).backward(); opt.step()
    return z.item()
for p in (0.6, 0.9): assert abs(fit(p) - gap(p)) < 1e-3

clamp = lambda p: min(max(p, 0.4), 0.6)
assert clamp(0.9) == 0.6 and clamp(0.5) == 0.5
assert round(gap(0.8), 2) == 1.39 == round(math.log(4), 2)
# Averaging over principles: three votes on one pair.
votes = [0.9, 0.7, 0.2]
print("mean of principles", sum(votes) / 3)
assert round(sum(votes) / 3, 2) == 0.6
z = torch.tensor(0.7, dtype=torch.double, requires_grad=True)
(-(0.6 * F.logsigmoid(z) + 0.4 * F.logsigmoid(-z))).backward()
assert math.isclose(z.grad.item(), torch.sigmoid(z).item() - 0.6)
