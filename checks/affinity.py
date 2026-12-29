import sys
from pathlib import Path
import torch

d = torch.double


def text(x, y, s, anchor="middle", size=12, colour="#1a1a1a"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{colour}" font-size="{size}">{s}</text>'


def box(x, y, w, h, fill="#fff", stroke="#555", width=1, extra=""):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="{width}"{extra}/>')


def line(x1, y1, x2, y2, stroke="#888", width=1, extra=""):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{width}"{extra}/>'


def figure(chapter, name, height, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {height}" font-family="sans-serif" '
           f'font-size="12" fill="#1a1a1a"><rect width="360" height="{height}" fill="#fff"/>{body}</svg>\n')
    path = Path("public/figures") / chapter / name
    if "--figures" in sys.argv:
        path.write_text(svg)
    assert path.read_text() == svg, f"rerun with --figures: {path}"


ct = torch.tensor([[.30, .26, .18], [.22, .28, .20], [.14, .24, .26]], dtype=d)
cs = torch.tensor([[.28, .20, .22], [.24, .26, .16], [.18, .18, .30]], dtype=d)
B = 3


def both(c):
    return torch.softmax(50 * c, 1), torch.softmax(50 * c, 0)


Pt, Rt = both(ct)
Ps, Rs = both(cs)


def loss(c):
    s = 50 * c
    rows = -(Pt * torch.log_softmax(s, 1)).sum(1)
    cols = -(Rt * torch.log_softmax(s, 0)).sum(0)
    return (rows.sum() + cols.sum()) / (2 * B)


for name, m in (("Pt", Pt), ("Rt", Rt), ("Ps", Ps), ("Rs", Rs)):
    print(name, [[round(x, 3) for x in r] for r in m.tolist()])
s = (50 * cs).clone().requires_grad_()
L = loss(s / 50)
L.backward()
grad = (Ps - Pt + Rs - Rt) / (2 * B)
torch.testing.assert_close(s.grad, grad)
c = cs.clone().requires_grad_()
loss(c).backward()
torch.testing.assert_close(c.grad, 50 * grad)
entropy = (-(Pt * Pt.log()).sum() - (Rt * Rt.log()).sum()) / (2 * B)
print("loss", L.item(), "floor", entropy.item())
print("cell(1,2) row", (Ps - Pt)[0, 1].item(), "col", (Rs - Rt)[0, 1].item(), "grad", grad[0, 1].item(), 50 * grad[0, 1].item())
assert round(L.item(), 3) == 0.728 and round(entropy.item(), 3) == 0.408
assert [round(Pt[0, 1].item(), 3), round(Rt[0, 1].item(), 3), round(Ps[0, 1].item(), 3), round(Rs[0, 1].item(), 3)] == [.119, .245, .017, .047]
assert round(grad[0, 1].item(), 4) == -0.0500 and round(50 * grad[0, 1].item(), 2) == -2.50

both_ways = (Ps - Pt)[1, 1].item(), (Rs - Rt)[1, 1].item()
print("cell(2,2)", both_ways, grad[1, 1].item())
assert both_ways[0] < 0 < both_ways[1] and round(grad[1, 1].item(), 3) == 0.010

# Rows of each row part sum to zero, and one pair gives no gradient
torch.testing.assert_close((Ps - Pt).sum(1), torch.zeros(3, dtype=d))
one = torch.tensor([[7.]], dtype=d, requires_grad=True)
(-(torch.softmax(one.detach(), 1) * torch.log_softmax(one, 1)).sum()).backward()
assert one.grad.item() == 0

# Matching both directions fixes the logits up to one shared constant; one direction does not
rowwise = ct + torch.tensor([[.02], [-.01], [0.]], dtype=d)
torch.testing.assert_close(both(rowwise)[0], Pt)
assert not torch.allclose(both(rowwise)[1], Rt)
for a, b in zip(both(ct + .05), (Pt, Rt)):
    torch.testing.assert_close(a, b)

# A shared rotation of both embeddings leaves every score unchanged
g = torch.Generator().manual_seed(0)
U, V = torch.randn(3, 4, generator=g, dtype=d), torch.randn(3, 4, generator=g, dtype=d)
Q = torch.linalg.qr(torch.randn(4, 4, generator=g, dtype=d))[0]
torch.testing.assert_close((U @ Q) @ (V @ Q).T, U @ V.T)

# The hard loss asks for a higher score at the matched cell (2, 2)
assert (Ps - 1 + Rs - 1)[1, 1] < 0

# With shared encoders a score can move against its own logit derivative
moved_against = 0
for seed in range(20):
    g = torch.Generator().manual_seed(seed)
    X, Y = torch.randn(3, 5, generator=g, dtype=d), torch.randn(3, 5, generator=g, dtype=d)
    A, C = (torch.randn(5, 2, generator=g, dtype=d).requires_grad_() for _ in range(2))
    unit = lambda v: v / v.norm(dim=1, keepdim=True)
    before = unit(X @ A) @ unit(Y @ C).T
    before.retain_grad()
    loss(before).backward()
    with torch.no_grad():
        after = unit(X @ (A - 1e-5 * A.grad)) @ unit(Y @ (C - 1e-5 * C.grad)).T
    moved_against += int((((after - before) * before.grad) > 1e-12).sum())
assert moved_against > 0

# Figure: cell (image 1, text 2) under row and column softmax
body = ""
for r, (model, P, R) in enumerate((("teacher", Pt, Rt), ("student", Ps, Rs))):
    top = 40 + r * 174
    body += text(8, top - 24, model, "start", 14)
    for c_, (label, M) in enumerate((("row softmax", P), ("column softmax", R))):
        left = 40 + c_ * 170
        body += text(left + 63, top - 8, label)
        for i in range(3):
            body += text(left - 6, top + 26 + 40 * i, f"I{i + 1}", "end", 11)
            for j in range(3):
                v = M[i, j].item()
                shade = int(255 - 150 * v)
                body += box(left + 42 * j, top + 40 * i, 42, 40, f"rgb({shade},{shade},255)")
                body += text(left + 42 * j + 21, top + 24 + 40 * i, f"{v:.3f}".lstrip("0"),
                             colour="#fff" if v > .7 else "#1a1a1a")
        for j in range(3):
            body += text(left + 42 * j + 21, top + 134, f"T{j + 1}", size=11)
        body += box(left + 42, top, 42, 40, "none", "#c2620a", 3)
        if c_ == 0:
            body += box(left, top, 126, 40, "none", "#1a1a1a", 1.5, ' stroke-dasharray="4 3"')
        else:
            body += box(left + 42, top, 42, 120, "none", "#1a1a1a", 1.5, ' stroke-dasharray="4 3"')
figure("affinity", "two-softmaxes.svg", 356, body)
print("affinity ok")
