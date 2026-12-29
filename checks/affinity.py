import math
import sys
from fractions import Fraction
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

# The opening uses the hard-target example from the CLIP chapter.
clip_logits = torch.tensor([[3., 2., 1.], [1., 2.5, 1.5], [2.8, .5, 2.]], dtype=d)
clip_row = clip_logits.softmax(1)[2, 0].item()
clip_column = clip_logits.softmax(0)[2, 0].item()
assert (round(clip_row, 3), round(clip_column, 3)) == (0.645, 0.419)
assert (clip_row + clip_column) / (2 * B) > 0


def directional_losses(logits):
    row_loss = -(Pt * logits.log_softmax(1)).sum(1).mean()
    column_loss = -(Rt * logits.log_softmax(0)).sum(0).mean()
    return row_loss, column_loss


def loss(c):
    return sum(directional_losses(50 * c)) / 2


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
assert tuple(round(value.item(), 3) for value in directional_losses(s)) == (0.875, 0.582)
kl = ((Pt * (Pt.log() - Ps.log())).sum() + (Rt * (Rt.log() - Rs.log())).sum()) / (2 * B)
torch.testing.assert_close(L - entropy, kl)
assert round(kl.item(), 3) == 0.320
assert [round(Pt[0, 1].item(), 3), round(Rt[0, 1].item(), 3), round(Ps[0, 1].item(), 3), round(Rs[0, 1].item(), 3)] == [.119, .245, .017, .047]
assert round(grad[0, 1].item(), 4) == -0.0500 and round(50 * grad[0, 1].item(), 2) == -2.50

both_ways = (Ps - Pt)[1, 1].item(), (Rs - Rt)[1, 1].item()
print("cell(2,2)", both_ways, grad[1, 1].item())
assert both_ways[0] < 0 < both_ways[1] and round(grad[1, 1].item(), 3) == 0.010

# Each directional error sums to zero along its softmax axis.
torch.testing.assert_close((Ps - Pt).sum(1), torch.zeros(B, dtype=d))
torch.testing.assert_close((Rs - Rt).sum(0), torch.zeros(B, dtype=d))
one = torch.tensor([[7.]], dtype=d, requires_grad=True)
(-(one.log_softmax(1) + one.log_softmax(0)).sum() / 2).backward()
assert one.grad.item() == 0

# Row shifts keep the row loss at its floor. A shared shift keeps both there.
rowwise = ct + torch.tensor([[.02], [-.01], [0.]], dtype=d)
shifted_rows, shifted_columns = both(rowwise)
torch.testing.assert_close(shifted_rows, Pt)
torch.testing.assert_close(50 * rowwise[:, 1], torch.tensor([14., 13.5, 12.], dtype=d))
assert round(shifted_columns[0, 1].item(), 3) == 0.574
assert round((loss(rowwise) - entropy).item(), 3) == 0.044
for a, b in zip(both(ct + .05), (Pt, Rt)):
    torch.testing.assert_close(a, b)
torch.testing.assert_close(loss(ct + .05), entropy)

# Compare the second directional derivative with the weighted row and column variances.
direction = torch.tensor([[1., -2., 0.], [3., 2., -1.], [0., 2., -3.]], dtype=d)
for w in (direction, torch.ones_like(direction)):
    step = torch.zeros((), dtype=d, requires_grad=True)
    perturbed = sum(directional_losses(s.detach() + step * w)) / 2
    first, = torch.autograd.grad(perturbed, step, create_graph=True)
    second, = torch.autograd.grad(first, step)
    row_variance = (Ps * (w - (Ps * w).sum(1, keepdim=True)).square()).sum(1)
    column_variance = (Rs * (w - (Rs * w).sum(0, keepdim=True)).square()).sum(0)
    torch.testing.assert_close(second, (row_variance.mean() + column_variance.mean()) / 2)
    if w is direction:
        assert second.item() > 0

for scale, expected in ((20, [.649, .292, .059]), (50, [.879, .119, .002]), (100, [.982, .018, 0.])):
    assert [round(p, 3) for p in torch.softmax(scale * ct[0], 0).tolist()] == expected

# A shared rotation of both embeddings leaves every score unchanged
g = torch.Generator().manual_seed(0)
U, V = torch.randn(3, 4, generator=g, dtype=d), torch.randn(3, 4, generator=g, dtype=d)
Q = torch.linalg.qr(torch.randn(4, 4, generator=g, dtype=d))[0]
torch.testing.assert_close((U @ Q) @ (V @ Q).T, U @ V.T)

# The hard loss asks for a higher score at the matched cell (2, 2)
hard_grad = (Ps + Rs - 2 * torch.eye(B, dtype=d)) / (2 * B)
assert round(hard_grad[1, 1].item(), 3) == -0.056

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

# Layer selection composes the index maps of successive cuts.
layers = list(range(12))
first_cut = layers[::12 // 9][:9]
assert first_cut[::9 // 6][:6] == list(range(6))
assert layers[::12 // 6][:6] == [0, 2, 4, 6, 8, 10]
channels = torch.tensor([3., 1., -1., -3.], dtype=d)
normalised = (channels - channels.mean()) / channels.std(correction=0)
assert [round(x, 2) for x in normalised[:2].tolist()] == [1.34, 0.45]
kept_channels = channels[:2]
assert ((kept_channels - kept_channels.mean()) / kept_channels.std(correction=0)).tolist() == [1., -1.]

# Retention targets and rounded parameter counts in TinyCLIP section 4.1 and Table 1.
laion_retained = (Fraction(1), Fraction(3, 4), Fraction(1, 2), Fraction(1, 4))
yfcc_retained = (Fraction(1), Fraction(1, 2), Fraction(1, 10))
assert [1 - after / before for before, after in zip(laion_retained, laion_retained[1:])] == [
    Fraction(1, 4), Fraction(1, 3), Fraction(1, 2)
]
assert [1 - after / before for before, after in zip(yfcc_retained, yfcc_retained[1:])] == [
    Fraction(1, 2), Fraction(4, 5)
]
assert sum((6, 16, 16)) == 38
assert [image + caption for image, caption in ((63, 31), (45, 18), (22, 10))] == [94, 63, 32]
teacher_params = 88 + 38
assert teacher_params == 126
assert [round(100 * (image + caption) / teacher_params) for image, caption in ((61, 29), (40, 19))] == [71, 47]
assert round(55.5 - 53.4, 1) == 2.1
assert 49.0 - 47.0 == 2.0

# MobileCLIP Tables 4c and 4d give the storage counts and epoch times.
online_hours, replay_hours, preparation_hours = 4.1, 1.3, 100
first_saving = math.floor(preparation_hours / (online_hours - replay_hours)) + 1
assert first_saving == 36
assert preparation_hours + 35 * replay_hours > 35 * online_hours
assert preparation_hours + 36 * replay_hours < 36 * online_hours
bytes_per_example = 2 * (30 + 6) * 768 * 2
assert bytes_per_example == 110_592
assert round(bytes_per_example * 12_800_000 / 10**12, 2) == 1.42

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
