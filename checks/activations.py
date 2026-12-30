from math import isclose

import torch
from torch.nn import functional as F


def derivative(output, inputs):
    return torch.autograd.grad(output, inputs, torch.ones_like(output))[0]


h = torch.tensor([-2, 0, 2, 5], dtype=torch.float64, requires_grad=True)
sigmoid_slopes = derivative(h.sigmoid(), h).tolist()
tanh_slopes = derivative(h.tanh(), h).tolist()
assert [f"{s:.2g}" for s in sigmoid_slopes[1::2]] == ["0.25", "0.0066"]
assert [round(s, 3) for s in sigmoid_slopes[::2]] == [0.105, 0.105]
assert [f"{s:.2g}" for s in tanh_slopes] == ["0.071", "1", "0.071", "0.00018"]
assert derivative(h.relu(), h).tolist() == [0, 0, 1, 1]
assert f"{4**-10:.2g}" == "9.5e-07"


def chain(input_value, bias, depth=10):
    start = torch.tensor(input_value, dtype=torch.float64, requires_grad=True)
    x = start
    factors = []
    for _ in range(depth):
        x = (4 * x + bias).sigmoid()
        factors.append(4 * x * (1 - x))
    gradient = derivative(x, start)
    torch.testing.assert_close(gradient, torch.stack(factors).prod(), atol=0, rtol=1e-12)
    return x.item(), gradient.item()


assert chain(0.5, -2) == (0.5, 1)
fixed_point, _ = chain(0.5, 0, depth=50)
assert round(fixed_point, 3) == 0.981
assert round(4 * fixed_point, 2) == 3.92
assert round(4 * fixed_point * (1 - fixed_point), 3) == 0.076
fixed_output, fixed_gradient = chain(fixed_point, 0)
assert isclose(fixed_output, fixed_point)
assert f"{fixed_gradient:.2g}" == "6.5e-12"
assert f"{chain(0.5, 0)[1]:.2g}" == "5.5e-11"


h = torch.tensor(-5.0, dtype=torch.float64, requires_grad=True)
target = torch.ones_like(h)
p = h.sigmoid()
log_gradient = derivative(F.binary_cross_entropy_with_logits(h, target), h)
squared_gradient = derivative((p - target).square() / 2, h)
assert f"{p.item():.2g}" == "0.0067"
assert round(log_gradient.item(), 3) == -0.993
assert round(squared_gradient.item(), 4) == -0.0066
assert round((log_gradient / squared_gradient).item(), -1) == 150

w = torch.tensor(1.0, requires_grad=True)
b = torch.tensor(-2.0, requires_grad=True)
x = torch.linspace(-1, 1, 5)
assert all(parameter.grad is None for parameter in (w, b))
(w * x + b).relu().sum().backward()
assert [w.grad.item(), b.grad.item()] == [0, 0]
assert ((0.9 * w * x + 0.9 * b) < 0).all()
assert ((w * (x + 3) + b).relu() > 0).any()

h = torch.tensor([-2.0, 2.0, 8.0], requires_grad=True)
assert derivative(F.leaky_relu(h, negative_slope=0.1), h).tolist()[1:] == [1, 1]
assert isclose(derivative(F.leaky_relu(h, negative_slope=0.1), h)[0].item(), 0.1, rel_tol=1e-6)
assert derivative(F.relu6(h), h).tolist() == [0, 1, 0]
z = torch.tensor([-3.0, -1.0, 0.0, 1.0, 3.0])
assert torch.equal((z - 1).relu() - (-z - 1).relu(), z.sign() * (z.abs() - 1).relu())
print("Activation slopes, chain derivatives, output gradients and ReLU examples passed.")
