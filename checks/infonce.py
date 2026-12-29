import math
import sys
from pathlib import Path
import torch
import torch.nn.functional as F

ratios = torch.tensor([6., 2., 1.], dtype=torch.double)
post = ratios / ratios.sum()
s = ratios.log().requires_grad_()
torch.testing.assert_close(s.softmax(0), post)
loss = s.logsumexp(0) - s[0]
torch.testing.assert_close(loss.item(), math.log(1.5))
loss.backward()
torch.testing.assert_close(s.grad, post - torch.tensor([1., 0., 0.]))
assert [round(v, 3) for v in post.tolist()] == [0.667, 0.222, 0.111]
assert round(math.log(1.5), 3) == 0.405 and round(math.log(3), 3) == 1.099

# Bayes rule by enumeration: a 4-symbol marginal and one conditional, K = 3 slots.
torch.manual_seed(0)
py = torch.rand(4, dtype=torch.double).softmax(0)
pyx = torch.rand(4, dtype=torch.double).softmax(0)
r = pyx / py
ys = torch.cartesian_prod(*[torch.arange(4)] * 3)
joint = torch.stack([pyx[ys[:, i]] * torch.stack([py[ys[:, j]] for j in range(3) if j != i]).prod(0)
                     for i in range(3)], 1) / 3
posterior = joint / joint.sum(1, keepdim=True)
torch.testing.assert_close(posterior, r[ys] / r[ys].sum(1, keepdim=True))
best = -(joint * posterior.log()).sum()
mi_x = (pyx * r.log()).sum()
mixture = joint.sum(1)
kl = (mixture * (mixture / py[ys].prod(1)).log()).sum()
torch.testing.assert_close(math.log(3) - best, mi_x - kl)
assert kl >= 0 and [round(math.log(k), 1) for k in (256, 65536)] == [5.5, 11.1]
for _ in range(100):  # no other score table does better
    other = (r.log() + 0.3 * torch.randn(4, dtype=torch.double))[ys].log_softmax(1)
    assert -(joint * other).sum() >= best - 1e-12
# Adding c(x) changes nothing.
torch.testing.assert_close((r.log() + 7)[ys].softmax(1), posterior)

u = F.normalize(torch.tensor([[1., 0.], [0., 1.]]), dim=1)
v = F.normalize(torch.tensor([[1., 1.], [-1., 2.]]), dim=1)
scores = u @ v.T / 0.5
target = torch.arange(2)
loss = (scores.logsumexp(1) - scores.diag()).mean()
torch.testing.assert_close(loss, F.cross_entropy(scores, target))


sample = """import torch
import torch.nn.functional as F

u = F.normalize(torch.tensor([[1., 0.], [0., 1.]]), dim=1)   # [B, d]
v = F.normalize(torch.tensor([[1., 1.], [-1., 2.]]), dim=1)  # [B, d]
scores = u @ v.T / 0.5                                       # [B, B]
loss = F.cross_entropy(scores, torch.arange(len(u)))         # partner on the diagonal
print(loss)"""
exec(sample)


def figure(name, height, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {height}" font-family="sans-serif" '
           f'font-size="13" fill="#1a1a1a"><rect width="360" height="{height}" fill="#fff"/>{body}</svg>\n')
    path = Path("public/figures/infonce") / name
    if "--figures" in sys.argv:
        path.write_text(svg)
    assert path.read_text() == svg, f"rerun with --figures: {path}"


body = ""
for left, title, values in ((0, "Uniform, no information", [1 / 3] * 3), (180, "Ratios 6, 2, 1", post.tolist())):
    body += f'<text x="{left + 90}" y="20" text-anchor="middle">{title}</text><path d="M{left + 20} 170H{left + 160}" stroke="#888"/>'
    for i, v in enumerate(values):
        bx, h = left + 30 + 45 * i, 180 * v
        body += f'<rect x="{bx}" y="{170 - h:.1f}" width="30" height="{h:.1f}" fill="#2563b0"/>'
        body += f'<text x="{bx + 15}" y="{162 - h:.1f}" text-anchor="middle">{v:.3f}</text>'
        body += f'<text x="{bx + 15}" y="188" text-anchor="middle">slot {i + 1}</text>'
figure("posterior.svg", 200, body)


# The two divergences exactly account for the loss of information with an imperfect score.
misfit = (mixture[:, None] * posterior * (posterior.log() - other)).sum()
gain = math.log(3) + (joint * other).sum()
torch.testing.assert_close(mi_x - gain, kl + misfit)
assert math.isclose((.06 / .01) / (.3 / .2), 4)
assert round(1 - .99**255, 3) == .923 and round(math.log(100), 3) == 4.605
assert math.isclose(math.log(65536), 2 * math.log(256))

# Under the all-negative law, the gap decreases under averaging.
variance = py @ (r - 1).square()
previous = mi_x
for count in range(2, 7):
    lists = torch.cartesian_prod(*([torch.arange(4)] * count))
    Q = py[lists].prod(1)
    R = r[lists].mean(1)
    gap = Q @ (R * R.log())
    assert 0 <= gap <= previous + 1e-12 and gap <= variance / count
    torch.testing.assert_close(Q @ (R - 1).square(), variance / count)
    omitted = (r[lists].sum(1, keepdim=True) - r[lists]) / (count - 1)
    torch.testing.assert_close(omitted.mean(1), R)
    assert (R * R.log() <= (omitted * omitted.log()).mean(1) + 1e-12).all()
    if count == 3:
        torch.testing.assert_close(gap, kl)
    previous = gap

# An independent partner with a query-dependent negative.
for flip in (0., .01, .5):
    # Fix X = 0 by symmetry and average over the two possible slots.
    neg = torch.tensor([1 - flip, flip], dtype=torch.double)
    law = torch.stack((neg.expand(2, 2), neg[:, None].expand(2, 2)), 2) / 4
    rows = law.flatten(0, 1)
    rows = rows[rows.sum(1) > 0]
    probs = rows / rows.sum(1, keepdim=True)
    risk = -torch.xlogy(rows, probs).sum().item()
    assert math.isclose(risk, .5 * math.log(2) - .5 * torch.special.xlogy(neg, neg).sum().item())
    assert (risk < math.log(2) - 1e-10) == (flip != .5)

# Free dot products can represent the row differences at the required rank.
joint_xy = torch.tensor([[.31, .04, .05], [.09, .21, .3]], dtype=torch.double)
ratio = joint_xy / (joint_xy.sum(1, keepdim=True) * joint_xy.sum(0))
D = ratio.log() - ratio[:, :1].log()
U, sigma, Vh = torch.linalg.svd(D, full_matrices=False)
torch.testing.assert_close(((U * sigma) @ Vh).softmax(1), ratio.log().softmax(1))
torch.testing.assert_close(ratio, joint_xy.T.div(joint_xy.sum(0)[:, None]).div(joint_xy.sum(1)).T)
torch.testing.assert_close((ratio.log() - math.log(4)).sigmoid(), ratio / (ratio + 4))
torch.testing.assert_close(F.cross_entropy(scores.flip(1), target.flip(0)), loss)
for tau in (.1, .5, 1.):
    row = torch.tensor([1., -1., -1.], dtype=torch.double) / tau
    assert math.isclose(-row.log_softmax(0)[0].item(), math.log1p(2 * math.exp(-2/tau)), abs_tol=1e-15)
for size in (2, 10, 100):
    particles = torch.arange(size)
    risks = torch.log1p((particles == 0).double())
    assert math.isclose(risks.mean().item(), math.log(2) / size)
# Correlated Gaussian pair, one coordinate: Var[r] under p(x)p(y), averaged over x, is e^(2I) - 1.
rho = .5
g = torch.linspace(-12, 12, 2401, dtype=torch.double)
x, y = g[:, None], g[None, :]
product = torch.exp(-(x*x + y*y) / 2) / (2 * math.pi)
dens = torch.exp(-(x*x - 2*rho*x*y + y*y) / (2 * (1 - rho*rho))) / (2 * math.pi * math.sqrt(1 - rho*rho))
var_r = torch.trapezoid(torch.trapezoid(dens.square() / product, g), g).item() - 1
info = -.5 * math.log(1 - rho*rho)
assert math.isclose(var_r, math.expm1(2 * info), rel_tol=1e-6)
assert round(math.expm1(4) / 512, 1) == .1 and round(math.expm1(16) / 512, -3) == 17000
# Table row 8 - log K, and the McAllester-Stratos cap for a million samples.
assert [round(8 - math.log(k), 1) for k in (64, 128, 256, 512)] == [3.8, 3.1, 2.5, 1.8]
assert round(2 * math.log(10**6) + 5) == 33
# Debiasing: the marginal is a mixture of same-class and other-class draws.
eta = .2
p_pos, p_neg, h = (torch.tensor(t, dtype=torch.double) for t in ([.7, .2, .1], [.1, .3, .6], [2., -1., 5.]))
p_all = eta * p_pos + (1 - eta) * p_neg
torch.testing.assert_close(p_neg @ h, (p_all @ h - eta * (p_pos @ h)) / (1 - eta))
# E[r] over true pairs is at least e^I.
assert (joint_xy * ratio).sum() >= (joint_xy * ratio.log()).sum().exp()
print("infonce ok")
