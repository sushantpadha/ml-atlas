import itertools
import math
import torch

def grpo_loss(logp, old, ref, reward, mask, eps=0.2, beta=0.04):
    A = (reward - reward.mean()) / (reward.std(correction=0) + 1e-6)
    ratio = (logp - old).exp()
    gain = torch.minimum(ratio * A[:, None], ratio.clamp(1 - eps, 1 + eps) * A[:, None])
    drift = (ref - logp).exp() - (ref - logp) - 1
    per_token = (gain - beta * drift) * mask
    return -(per_token.sum(1) / mask.sum(1)).mean()

torch.manual_seed(0)
logp = (torch.rand(4, 3, dtype=torch.double) * -2).requires_grad_(True)
old, ref = logp.detach().clone(), logp.detach().clone()
mask = torch.tensor([[1, 1, 1], [1, 1, 0], [1, 0, 0], [1, 1, 1]], dtype=torch.double)
reward = torch.tensor([1, 0, 0, 0], dtype=torch.double)
grpo_loss(logp, old, ref, reward, mask).backward()
print(-logp.grad * 4)

# Row by row: advantage over length, on real tokens only.
A = [math.sqrt(3), -1 / math.sqrt(3), -1 / math.sqrt(3), -1 / math.sqrt(3)]
want = torch.stack([A[i] / mask[i].sum() * mask[i] for i in range(4)])
torch.testing.assert_close(-logp.grad * 4, want, atol=1e-5, rtol=0)
assert [round(a, 2) for a in A] == [1.73, -0.58, -0.58, -0.58]
assert [round(A[1] / n, 2) for n in (1, 2, 3)] == [-0.58, -0.29, -0.19] and round(A[1] / 100, 4) == -0.0058

def advantages(right, G=4):
    r = torch.tensor([1.] * right + [0.] * (G - right), dtype=torch.double)
    s = r.std(correction=0)
    return ((r - r.mean()) / s).tolist() if s > 0 else [0.] * G
table = {k: (round(advantages(k)[0], 2), round(advantages(k)[-1], 2)) for k in range(5)}
print("right of 4: advantage of a right and of a wrong answer", table)
assert table == {0: (0, 0), 1: (1.73, -0.58), 2: (1, -1), 3: (0.58, -1.73), 4: (0, 0)}
wide = advantages(1, 16)
print("one right of 16", round(wide[0], 2), round(wide[-1], 2))
assert round(wide[0], 2) == 3.87 and round(wide[-1], 2) == -0.26

# Exact expectation over all groups of three draws from three answers.
s = torch.tensor([0.3, -0.5, 0.1], dtype=torch.double, requires_grad=True)
R = torch.tensor([1., 0., 0.4], dtype=torch.double)
p = s.softmax(0); true, = torch.autograd.grad((p * R).sum(), s); p = p.detach()
eye = torch.eye(3, dtype=torch.double)
def expected(baseline, G=3):
    total = torch.zeros(3, dtype=torch.double)
    for g in itertools.product(range(3), repeat=G):
        w = math.prod(p[i].item() for i in g); r = R[list(g)]
        total += w * sum((r[k] - baseline(r, k)) * (eye[i] - p) for k, i in enumerate(g)) / G
    return total
group = expected(lambda r, k: r.mean())
others = expected(lambda r, k: (r.sum() - r[k]) / (len(r) - 1))
print("true", true, "group mean", group, "mean of the others", others)
torch.testing.assert_close(others, true)
torch.testing.assert_close(group, true * 2 / 3)

# The drift term estimates KL(policy || reference) and is never negative.
q, t = torch.tensor([.5, .3, .2], dtype=torch.double), torch.tensor([.6, .1, .3], dtype=torch.double)
term = t / q - (t / q).log() - 1
assert (term >= 0).all()
torch.testing.assert_close((q * term).sum(), (q * (q / t).log()).sum())

# Dividing by the spread gives rare successes a larger total push than an even split.
push = lambda k, G=16: sum(abs(a) for a in advantages(k, G)) / G
print("mean push per answer", {k: round(push(k), 2) for k in (1, 8, 15)})
raw = lambda k, G=16: 2 * (k / G) * (1 - k / G)
assert round(push(1) / raw(1), 1) == 4.1 and round(push(8) / raw(8), 1) == 2.0
