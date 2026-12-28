import math
import sys
from pathlib import Path
import torch
import torch.nn.functional as F


def figure(name, height, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {height}" font-family="sans-serif" '
           f'font-size="13" fill="#1a1a1a"><rect width="360" height="{height}" fill="#fff"/>{body}</svg>\n')
    path = Path("public/figures/deit") / name
    if "--figures" in sys.argv:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(svg)
    assert path.read_text() == svg, f"rerun with --figures: {path}"


def text(x, y, s, anchor="middle", extra=""):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" {extra}>{s}</text>'


def arrow(x1, y1, x2, y2, color="#1a1a1a", dash=""):
    a = math.atan2(y2 - y1, x2 - x1)
    head = " ".join(f"{x2 - 8 * math.cos(a + d):.1f},{y2 - 8 * math.sin(a + d):.1f}" for d in (0.4, -0.4))
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{color}" stroke-width="1.5" fill="none"{extra}/>'
            f'<polygon points="{x2},{y2} {head}" fill="{color}"/>')


def box(x, y, w, h, label, fill="#f2f2f2"):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{fill}" stroke="#666"/>'
            + text(x + w / 2, y + h / 2 + 5, label))


def ce(logits, c):
    return -logits.log_softmax(0)[c].item()


z_class = torch.tensor([2.0, 1.0, 0.0], dtype=torch.double)
z_dist = torch.tensor([0.5, 2.0, 0.0], dtype=torch.double)
pc, pd = z_class.softmax(0), z_dist.softmax(0)
assert [round(v, 3) for v in pc.tolist()] == [0.665, 0.245, 0.090]
assert [round(v, 3) for v in pd.tolist()] == [0.164, 0.736, 0.100], pd
assert [round(v, 3) for v in (pc + pd).tolist()] == [0.829, 0.981, 0.190], pc + pd
assert (pc + pd).argmax().item() == 1
loss = 0.5 * (ce(z_class, 0) + ce(z_dist, 1))
assert round(ce(z_class, 0), 3) == 0.408 and round(ce(z_dist, 1), 3) == 0.306 and round(loss, 3) == 0.357, loss

# One head with two hard targets has its minimum at one half each.
z = torch.zeros(3, dtype=torch.double, requires_grad=True)
opt = torch.optim.LBFGS([z], lr=0.5, max_iter=500, line_search_fn="strong_wolfe")


def closure():
    opt.zero_grad()
    value = -0.5 * (z.log_softmax(0)[0] + z.log_softmax(0)[1])
    value.backward()
    return value


opt.step(closure)
assert torch.allclose(z.softmax(0)[:2], torch.tensor([0.5, 0.5], dtype=torch.double), atol=1e-3)
assert round(math.log(2), 3) == 0.693

sample = """import torch
import torch.nn.functional as F

B, N, d, C = 2, 4, 16, 3
block = torch.nn.TransformerEncoderLayer(d, 2, 32, dropout=0.0, batch_first=True, norm_first=True)
class_token = torch.randn(1, 1, d, requires_grad=True)
dist_token = torch.randn(1, 1, d, requires_grad=True)
class_head, dist_head = torch.nn.Linear(d, C), torch.nn.Linear(d, C)

patches = torch.randn(B, N, d)                       # embedded patches with positions
x = torch.cat([class_token.expand(B, -1, -1), dist_token.expand(B, -1, -1), patches], 1)
x = block(x)                                         # [B, N + 2, d]
z_class, z_dist = class_head(x[:, 0]), dist_head(x[:, 1])
y = torch.tensor([0, 2])                             # labels
y_teacher = torch.tensor([1, 2])                     # teacher argmax, no gradient
loss = 0.5 * (F.cross_entropy(z_class, y) + F.cross_entropy(z_dist, y_teacher))
loss.backward()
prediction = (z_class.softmax(1) + z_dist.softmax(1)).argmax(1)
print(loss, prediction)"""
exec(sample)


def grads(value):
    params = [class_token, dist_token, class_head.weight, dist_head.weight]
    out = torch.autograd.grad(value, params, allow_unused=True, retain_graph=True)
    return [g is not None and g.abs().sum().item() > 0 for g in out]


x = torch.cat([class_token.expand(B, -1, -1), dist_token.expand(B, -1, -1), patches], 1)
x = block(x)
assert grads(F.cross_entropy(class_head(x[:, 0]), y)) == [True, True, True, False]
assert grads(F.cross_entropy(dist_head(x[:, 1]), y_teacher)) == [True, True, False, True]

body = ""
for x0, label in [(30, "class"), (130, "distil"), (230, "patches (N)")]:
    body += box(x0, 8, 92, 28, label) + arrow(x0 + 46, 36, x0 + 46, 56)
body += box(30, 58, 292, 34, "shared transformer blocks", "#e3ecf7")
body += arrow(76, 92, 76, 116) + arrow(176, 92, 176, 116)
body += box(30, 118, 92, 28, "class head") + box(130, 118, 92, 28, "distil head")
body += arrow(76, 146, 76, 168) + arrow(176, 146, 176, 168)
body += text(76, 185, "CE with label") + text(176, 185, "CE with teacher")
body += text(76, 204, "y = cat", extra='fill="#2563b0"') + text(176, 204, "argmax = dog", extra='fill="#c2571a"')
body += box(244, 130, 108, 40, "frozen teacher") + arrow(244, 166, 224, 190, dash="4 3")
body += text(298, 190, "same image") + text(298, 207, "no gradient")
figure("two-paths.svg", 218, body)

print("deit ok")
