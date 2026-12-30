import torch
import torch.nn.functional as F

x = torch.tensor([[2., 1.]])
W = torch.tensor([[1., 0.], [0., 1.], [-1., 1.]], requires_grad=True)
target = torch.tensor([1])
before = x @ W.T
F.cross_entropy(before, target).backward()
with torch.no_grad():
    after = x @ (W - 0.2 * W.grad).T
print(before.softmax(1), after.softmax(1))
print(W.grad)

import math
near = lambda a, b, tol=6e-4: torch.testing.assert_close(torch.as_tensor(a).detach().double(), torch.as_tensor(b, dtype=torch.double), atol=tol, rtol=0)
s = before.detach()[0]
p, q = s.softmax(0), after[0].softmax(0)
assert s.tolist() == [2, 1, -1]
near(s.exp(), [7.39, 2.72, 0.37], 5e-3); near(s.exp().sum(), 10.48, 6e-3)
near(p, [0.705, 0.260, 0.035]); near(q, [0.376, 0.587, 0.037]); near(after[0], [1.295, 1.740, -1.035])
near(-p[1].log(), 1.35, 1e-2); near(math.log(3), 1.10, 2e-3)
miss = p - torch.tensor([0., 1., 0.])
near(miss, [0.705, -0.740, 0.035]); near(miss.sum(), 0, 1e-6)
near(W.grad, torch.outer(miss, x[0]).tolist(), 1e-6)
near(after[0], (s - miss).tolist(), 1e-6)
near((s + 5).softmax(0), p.tolist(), 1e-6)
near(torch.tensor([1.3, 0.2]).softmax(0)[0], torch.sigmoid(torch.tensor(1.1)).item(), 1e-6)
near(p[0] / p[1], math.e, 1e-4)

# A mixed target: the push vanishes when the shares match it.
t = torch.tensor([0.7, 0.3, 0.])
z = torch.tensor([math.log(0.7), math.log(0.3), -40.], requires_grad=True)
loss = -(t * z.log_softmax(0)).sum()
loss.backward()
near(z.grad, [0, 0, 0], 1e-6); near(loss, 0.61, 2e-3)

# Finite differences agree with p minus t for a random case, in batches too.
torch.manual_seed(0)
S, T = torch.randn(5, 4, dtype=torch.double), torch.rand(5, 4, dtype=torch.double).softmax(1)
f = lambda A: -(T * A.log_softmax(1)).sum() / 5
E = torch.zeros(5, 4, dtype=torch.double); E[2, 3] = 1e-5
near((f(S + E) - f(S - E)) / 2e-5, ((S.softmax(1) - T)[2, 3] / 5).item(), 1e-8)
# The same row added to every class leaves the shares alone.
near((x @ (W + torch.tensor([0.4, -0.7])).T).softmax(1)[0], p.tolist(), 1e-6)

# Class rows supplied by captions: the CLIP batch loss is this loss with targets on the diagonal.
I, C = F.normalize(torch.randn(4, 3), dim=1), F.normalize(torch.randn(4, 3), dim=1)
G = 10 * I @ C.T
rows = sum(-G[i].log_softmax(0)[i] for i in range(4)) / 4
near(F.cross_entropy(G, torch.arange(4)), rows.item(), 1e-5)

# Prediction prompt: the photo's features are doubled.
print("doubled", (2 * s).softmax(0))
near((2 * s).softmax(0), [0.879, 0.119, 0.002], 1e-3)

fig = {f"{k}{i}": f"{110 * v:.1f}" for k, r in (("b", p.tolist()), ("a", q.tolist())) for i, v in enumerate(r)}
page = open("book/chapters/softmax.mdx").read()
assert all(p in page for p in fig.values())

# Verify the log-partition gradient and covariance Hessian.
scores = torch.tensor([2.0, 1.0, -1.0], dtype=torch.double, requires_grad=True)
probabilities = scores.softmax(0).detach()
partition = lambda values: torch.logsumexp(values, dim=0)
torch.testing.assert_close(
    torch.autograd.functional.jacobian(partition, scores), probabilities
)
hessian = torch.autograd.functional.hessian(partition, scores)
torch.testing.assert_close(
    hessian, torch.diag(probabilities) - torch.outer(probabilities, probabilities)
)
eigenvalues = torch.linalg.eigvalsh(hessian)
assert abs(eigenvalues[0]) < 1e-12
assert 0 < eigenvalues[1] <= eigenvalues[2] <= 0.5
binary_hessian = torch.autograd.functional.hessian(
    partition, torch.zeros(2, dtype=torch.double)
)
near(torch.linalg.eigvalsh(binary_hessian)[-1], 0.5, 1e-12)

# The two extreme shifts have the same probabilities after stabilisation.
low = torch.tensor([-1000.0, -999.0, -1000.0], dtype=torch.double)
high = low + 2000
assert low.exp().sum() == 0 and torch.isinf(high.exp()).all()
torch.testing.assert_close(low.softmax(0), high.softmax(0))
near(high.softmax(0), [0.212, 0.576, 0.212])

# Enumerate the corrected, single-negative draws in the harbour example.
def expected_sampled_gradient(proposal):
    result = torch.zeros_like(scores)
    for candidate, mass in zip((0, 2), proposal):
        logits = torch.stack((scores[1], scores[candidate] - mass.log()))
        loss = -logits.log_softmax(0)[0]
        result += mass * torch.autograd.grad(loss, scores)[0]
    return result

uniform = torch.tensor([0.5, 0.5], dtype=torch.double)
near(expected_sampled_gradient(uniform), [0.422, -0.529, 0.107])
model_proposal = scores.detach()[[0, 2]].softmax(0)
full_gradient = probabilities - torch.tensor([0.0, 1.0, 0.0], dtype=torch.double)
torch.testing.assert_close(expected_sampled_gradient(model_proposal), full_gradient)
