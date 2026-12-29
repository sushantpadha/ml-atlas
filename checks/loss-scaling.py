import torch

h = torch.float16
tiny = torch.tensor(2.**-24, dtype=h)
assert tiny > 0 and round(2**-24 * 1e8, 0) == 6 and torch.tensor(2.**-26, dtype=h) == 0
half_tiny = 2.**-25
assert torch.tensor(half_tiny, dtype=h) == 0
assert torch.tensor(1.5 * half_tiny, dtype=h) == tiny
assert torch.tensor(65519., dtype=h) == 65504
assert torch.isinf(torch.tensor(65520., dtype=h))
a = torch.tensor(1e-4, dtype=h)
assert a * a == 0
S = 1024.
lifted = (a * S) * a
assert lifted > 0
back = lifted.float() / S
assert abs(back / 1e-8 - 1) < .05
assert (lifted / S) == 0                      # dividing in float16 loses it again
assert 65504 / 2**-24 > 1e12 and round(65504 / 2**-24 / 1e12, 1) == 1.1

# the gradient of a scaled loss is the scaled gradient, also for activations
torch.manual_seed(0)
x = torch.randn(5, 3, dtype=torch.double)
w = torch.randn(3, 2, dtype=torch.double, requires_grad=True)
z = x @ w
loss = z.tanh().square().mean()
g = torch.autograd.grad(loss, (z, w), retain_graph=True)
gs = torch.autograd.grad(S * loss, (z, w))
for p, q in zip(g, gs):
    torch.testing.assert_close(S * p, q)

def scaler(largest, steps, scale=65536., interval=2000):
    good, skipped, log = 0, 0, []
    for t in range(steps):
        log.append(scale)
        if torch.isinf(torch.tensor(scale * largest).to(h)):
            scale, good, skipped = scale / 2, 0, skipped + 1
        else:
            good += 1
            if good == interval:
                scale, good = scale * 2, 0
    return skipped, log
skipped, log = scaler(10., 10)
assert skipped == 4 and log[:5] == [65536, 32768, 16384, 8192, 4096] and log[-1] == 4096
skipped, log = scaler(10., 2010)
assert skipped == 5 and max(log[100:]) == 8192   # one probe upward after 2000 good steps
s = torch.amp.GradScaler("cpu")
assert (s.get_scale(), s.get_growth_factor(), s.get_backoff_factor(), s.get_growth_interval()) == (65536, 2, .5, 2000)
# the two-layer quiz
assert 65520 / 1000 == 65.52 and 65.52 * 1e-11 < 2**-25
# figure: 7 px per power of two, zero at x = 245
X = lambda e: 245 + 7 * e
assert [X(e) for e in (-30, -24, -14, -4, 0, 16, -20, 6)] == [35, 77, 147, 217, 245, 357, 105, 287]
print("ok")
