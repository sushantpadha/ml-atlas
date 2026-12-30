import math
import sys
from pathlib import Path
import torch
import torch.nn.functional as F

torch.set_default_dtype(torch.float64)


def figure(name, height, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {height}" font-family="sans-serif" '
           f'font-size="13" fill="#1a1a1a"><rect width="360" height="{height}" fill="#fff"/>{body}</svg>\n')
    path = Path("public/figures/noise") / name
    if "--figures" in sys.argv:
        path.write_text(svg)
    assert path.read_text() == svg, f"rerun with --figures: {path}"


p = torch.tensor([0.2, 0.6, 0.2])
P = torch.tensor([True, True, False])


def grads(s):
    out = []
    for name in ("diagonal", "uniform", "total"):
        v = s.clone().requires_grad_()
        logp = v.log_softmax(0)
        if name == "diagonal":
            loss = -logp[0]
        elif name == "uniform":
            loss = -logp[P].mean()
        else:
            loss = -torch.logsumexp(logp[P], 0)
        loss.backward()
        out.append(v.grad)
    return out


y = torch.tensor([1., 0., 0.])
expected = [p - y, p - P / 2, p - torch.where(P, p / p[P].sum(), torch.zeros(3))]
for got, want in zip(grads(p.log()), expected):
    torch.testing.assert_close(got, want)
    print(got.tolist())
torch.testing.assert_close(expected[0], torch.tensor([-.8, .6, .2]))
torch.testing.assert_close(expected[1], torch.tensor([-.3, .1, .2]))
torch.testing.assert_close(expected[2], torch.tensor([-.05, -.15, .2]))

# Two identical images with different captions give identical rows.
torch.manual_seed(0)
S = torch.randn(3, 3)
S[1] = S[0]
assert torch.all(S.softmax(0)[:2].min(0).values <= 0.5)
assert -S.softmax(1)[0, 0].log() - S.softmax(1)[1, 1].log() >= 2 * math.log(2) - 1e-12
assert -S.softmax(0)[0, 0].log() >= math.log(2)

# Latent classes: probability a batch of B holds another example of the anchor class.
for classes, B in ((1000, 256), (1000, 32768)):
    rho = 1 / classes
    print(classes, B, 1 - (1 - rho) ** (B - 1), (B - 1) * rho)
assert abs(1 - 0.999**255 - 0.225) < 5e-4 and abs(32767 * 0.001 - 32.8) < 0.05


body = '<text x="8" y="16">Loss derivative for each logit in one row</text>'
body += '<text x="8" y="34">p = (0.2, 0.6, 0.2). Caption 2 also fits.</text>'
for k, (title, g) in enumerate(zip(("Diagonal target", "Uniform over two positives", "Total positive mass"), expected)):
    y0 = 100 + 105 * k
    body += f'<text x="8" y="{y0 - 42}" font-weight="bold">{title}</text>'
    body += f'<path d="M70 {y0}H350" stroke="#888"/>'
    for j in range(3):
        x = 100 + 90 * j
        h = 40 * g[j].item()
        colour = "#2563b0" if h < 0 else "#c2620a"
        body += f'<rect x="{x}" y="{min(y0, y0 - h):.1f}" width="40" height="{abs(h):.1f}" fill="{colour}"/>'
        ty = y0 + 14 if h > 0 else y0 - 5
        body += f'<text x="{x + 20}" y="{ty}" text-anchor="middle">{g[j].item():+.2f}</text>'
body += '<text x="120" y="360" text-anchor="middle">own (1)</text><text x="210" y="360" text-anchor="middle">other (2)</text><text x="300" y="360" text-anchor="middle">unrelated (3)</text>'
body += '<text x="8" y="382" fill="#555">Above zero, descent lowers the logit.</text>'
figure("gradients.svg", 392, body)
torch.set_default_dtype(torch.float32)  # later scripts share this process
print("noise ok")

assert (0.5 + (0.5 - 1)) / 2 == 0

# Debiasing: the marginal is a mixture of same-class and other-class draws.
eta = .2
p_pos, p_neg, h = (torch.tensor(t, dtype=torch.double) for t in ([.7, .2, .1], [.1, .3, .6], [2., -1., 5.]))
p_all = eta * p_pos + (1 - eta) * p_neg
torch.testing.assert_close(p_neg @ h, (p_all @ h - eta * (p_pos @ h)) / (1 - eta))
