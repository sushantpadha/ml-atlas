import torch

half = torch.tensor(1., dtype=torch.float16)
full = torch.tensor(1., dtype=torch.float32)
for _ in range(1000):
    half += 1e-4
    full += 1e-4
print(half.item(), round(full.item(), 3))

torch.manual_seed(0)
layer = torch.nn.Linear(64, 64)
x = torch.randn(8, 64)
with torch.autocast("cpu", dtype=torch.bfloat16):
    y = layer(x)
y.float().sum().backward()
print(layer.weight.dtype, y.dtype, layer.weight.grad.dtype)

import math
assert half.item() == 1 and abs(full.item() - 1.1) < 1e-3
assert y.dtype == torch.bfloat16 and layer.weight.grad.dtype == torch.float32
f16, b16, f32 = map(torch.finfo, (torch.float16, torch.bfloat16, torch.float32))
assert f16.max == 65504 and round(b16.max / 1e38, 1) == 3.4 and round(f32.max / 1e38, 1) == 3.4
assert f16.eps == 2**-10 and b16.eps == 2**-7 and b16.eps / f16.eps == 8
assert round(f16.eps, 5) == .00098 and round(b16.eps, 4) == .0078
assert round(f16.smallest_normal * 1e5, 1) == 6.1 and 1e-6 < f16.smallest_normal
assert abs(1e-6 - torch.tensor(1e-6, dtype=torch.float16).item()) / 1e-6 > .01
assert abs(1e-6 - torch.tensor(1e-6, dtype=torch.bfloat16).item()) / 1e-6 < 2**-8
# rounding threshold at one
for t, thr in ((torch.float16, 2**-11), (torch.bfloat16, 2**-8)):
    one = torch.tensor(1., dtype=torch.float64)
    assert (one + .99 * thr).to(t) == 1 and (one + 1.01 * thr).to(t) > 1
assert round(2**-11, 5) == .00049 and round(2**-8, 4) == .0039
# memory table, in GB
w, a = .1, 1.
full_total = w * 4 * 4 + a * 4
mixed_total = w * 4 * 4 + w * 2 + a * 2
assert math.isclose(full_total, 5.6) and math.isclose(mixed_total, 3.8)
assert math.isclose(w * 16, 1.6)
assert math.exp(12) > 65504 > math.exp(11)
# figure: 12 px per bit
assert 12 + 8 * 12 == 108 and 12 + 5 * 12 == 72 and 32 * 12 == 384 and 16 * 12 == 192
# a step toward zero from a power of two has half the threshold
one = torch.tensor(1., dtype=torch.float64)
assert (one - .99 * 2**-12).to(torch.float16) == 1 and (one - 1.01 * 2**-12).to(torch.float16) < 1
# memory formula and peak ratios
for W, A in [(1e8, 1e9), (1e9, 5e8)]:
    assert (16 * W + 4 * A) - (18 * W + 2 * A) == 2 * A - 2 * W
assert round((5.6 - 3.8) / 5.6, 2) == .32 and 2 * 5e8 - 2 * 1e9 == -1e9
assert 312 / 19.5 == 16 and 312 / 156 == 2
print("ok")
