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

q = F.normalize(torch.tensor([[1., 0.], [0., 1.]]), dim=1)
k = F.normalize(torch.tensor([[1., 1.], [-1., 2.]]), dim=1)
scores = q @ k.T / 0.5
target = torch.arange(2)
loss = (scores.logsumexp(1) - scores.diag()).mean()
torch.testing.assert_close(loss, F.cross_entropy(scores, target))


sample = """import torch
import torch.nn.functional as F

q = F.normalize(torch.tensor([[1., 0.], [0., 1.]]), dim=1)   # [B, d]
k = F.normalize(torch.tensor([[1., 1.], [-1., 2.]]), dim=1)  # [B, d]
scores = q @ k.T / 0.5                                       # [B, B]
loss = F.cross_entropy(scores, torch.arange(len(q)))         # partner on the diagonal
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
print("infonce ok")
