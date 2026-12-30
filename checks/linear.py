import torch

wagons = torch.tensor([0., 1., 2.])
wait = torch.tensor([1., 2., 6.])
X = torch.stack([torch.ones(3), wagons], dim=1)
w = torch.linalg.lstsq(X, wait[:, None]).solution[:, 0]
misses = wait - X @ w
print(w, misses, X.T @ misses)

walk = torch.zeros(2)
for step in range(400):
    walk -= 0.2 * 2 / 3 * X.T @ (X @ walk - wait)
print(walk)

close = lambda a, b, tol=1e-5: torch.testing.assert_close(torch.as_tensor(a, dtype=torch.double), torch.as_tensor(b, dtype=torch.double), atol=tol, rtol=0)
close(w, [0.5, 2.5]); close(misses, [0.5, -1, 0.5]); close(X.T @ misses, [0, 0]); close(walk, [0.5, 2.5], 1e-3)
assert (X.T @ X).tolist() == [[3, 3], [3, 5]] and (X.T @ wait).tolist() == [9, 14]
close(misses.square().sum(), 1.5); close(w @ torch.tensor([1., 3.]), 8)

# The gradient formula agrees with autograd at an arbitrary point.
v = torch.tensor([0.3, -1.2], requires_grad=True)
(X @ v - wait).square().mean().backward()
close(v.grad, 2 / 3 * X.T @ (X @ v.detach() - wait))

# Distance alone picks up the time of the stops.
km, stops = torch.tensor([1., 2., 3., 4.]), torch.tensor([0., 1., 1., 2.])
time = 2 * km + 3 * stops
assert time.tolist() == [2, 7, 9, 14]
one = torch.ones(4)
fit = lambda *c, t=time: torch.linalg.lstsq(torch.stack(c, 1), t[:, None]).solution[:, 0]
print("alone", fit(one, km), "both", fit(one, km, stops))
close(fit(one, km)[1], 3.8, 1e-4); close(fit(one, km, stops), [0, 2, 3], 1e-4)

# Without the offset, with other units, and with a random feature.
s = (wagons @ wait / (wagons @ wagons)).item()
close(s, 2.8); close((wait - s * wagons).square().sum(), 1.8)
close(fit(torch.ones(3), wagons / 12, t=wait), [0.5, 30], 1e-4)
torch.manual_seed(0)
F, t = torch.randn(30, 3, dtype=torch.double), torch.randn(30, dtype=torch.double)
sse = lambda A: (t - A @ torch.linalg.lstsq(A, t[:, None]).solution[:, 0]).square().sum()
assert sse(torch.cat([F, torch.randn(30, 1, dtype=torch.double)], 1)) < sse(F)

# Spread of the slope under noise of standard deviation one.
noise = torch.randn(200000, 3, dtype=torch.double)
P = torch.linalg.pinv(X.double())
slopes = noise @ P[1]
close(slopes.var(), 1 / ((wagons - 1).square().sum().item()), 0.01)
close(torch.linalg.inv(X.T @ X)[1, 1], 0.5)

# Prediction prompt: the last wait becomes 9.
print("moved", fit(torch.ones(3), wagons, t=torch.tensor([1., 2., 9.])))
close(fit(torch.ones(3), wagons, t=torch.tensor([1., 2., 9.])), [0, 4], 1e-4)

# Omitted feature, step limit, duplicated rows and the Gauss-Markov identity.
close(fit(one, km, t=stops)[1], 0.6, 1e-4)
close(2 / torch.linalg.eigvalsh(2 / 3 * X.T @ X)[-1], 0.419, 5e-4)
twice, wait2 = X.double().repeat(2, 1), wait.double().repeat(2)
close(torch.linalg.pinv(twice) @ wait2, [0.5, 2.5]); close(torch.linalg.inv(twice.T @ twice), torch.linalg.inv(X.double().T @ X.double()) / 2)
D = torch.tensor([[1., -2., 1.], [0.5, -1., 0.5]], dtype=torch.double)  # rows orthogonal to both columns
A = P + D
close(D @ X.double(), [[0, 0], [0, 0]]); close(A @ A.T, torch.linalg.inv(X.double().T @ X.double()) + D @ D.T)

Y = lambda m: f"{190 - 20 * m:.0f}"
fig = {"y0": Y(0.5), "y1": Y(3), "y2": Y(5.5), "y3": Y(8), "t0": Y(1), "t1": Y(2), "t2": Y(6)}
page = open("book/chapters/linear.mdx").read()
assert all(p in page for p in fig.values())
