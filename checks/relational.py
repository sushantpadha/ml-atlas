import math
import sys
from pathlib import Path
import torch
import torch.nn.functional as F


def figure(name, height, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {height}" font-family="sans-serif" '
           f'font-size="13" fill="#1a1a1a"><rect width="360" height="{height}" fill="#fff"/>{body}</svg>\n')
    path = Path("public/figures/relational") / name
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


def potentials(p):
    d = torch.cdist(p, p)
    pairs = torch.triu_indices(3, 3, 1)
    dist = d[pairs[0], pairs[1]]
    cos = []
    for j, (i, k) in enumerate([(1, 2), (0, 2), (0, 1)]):
        u, v = F.normalize(p[i] - p[j], dim=0), F.normalize(p[k] - p[j], dim=0)
        cos.append(u @ v)
    return dist, dist / dist.mean(), torch.stack(cos)


T = torch.tensor([[0., 0.], [4., 0.], [0., 3.]], dtype=torch.double)
R = torch.tensor([[0., -1.], [1., 0.]], dtype=torch.double)
similar = 2 * T @ R.T + torch.tensor([7., -1.], dtype=torch.double)
shear = T @ torch.tensor([[1., 0.], [0.5, 1.]], dtype=torch.double)
t, s, h = potentials(T), potentials(similar), potentials(shear)
torch.testing.assert_close(t[1], s[1])
torch.testing.assert_close(t[2], s[2])
assert [round(v, 3) for v in t[0].tolist()] == [4, 3, 5]
assert [round(v, 3) for v in t[1].tolist()] == [1, 0.75, 1.25]
assert [round(v, 3) for v in h[0].tolist()] == [4, 3.354, 3.905], h[0]
assert [round(v, 3) for v in h[1].tolist()] == [1.066, 0.894, 1.041], h[1]
assert [round(v, 3) for v in t[2].tolist()] == [0, 0.8, 0.6], t[2]
assert [round(v, 3) for v in h[2].tolist()] == [0.447, 0.64, 0.401], h[2]
dist_loss = F.huber_loss(h[1], t[1], reduction="sum", delta=1.0)
angle_loss = F.huber_loss(h[2], t[2], reduction="sum", delta=1.0)
print(dist_loss.item(), angle_loss.item())
assert round(dist_loss.item(), 3) == 0.034 and round(angle_loss.item(), 3) == 0.133
# Distances alone recover the angles, by the law of cosines
for v in (t, h):
    a, b, c = v[1].tolist()  # sides 01, 02, 12 over their mean
    law = [(a * a + b * b - c * c) / (2 * a * b), (a * a + c * c - b * b) / (2 * a * c), (b * b + c * c - a * a) / (2 * b * c)]
    torch.testing.assert_close(torch.tensor(law, dtype=torch.double), v[2])
B = 128
assert B * (B - 1) // 2 == 8128 and B * (B - 1) * (B - 2) // 2 == 1024128

sample = """import torch
import torch.nn.functional as F

def relations(x):                          # [B, width], rows distinct
    B = len(x)
    off = ~torch.eye(B, dtype=torch.bool)
    d = torch.cdist(x, x)                  # [B, B]
    dist = d[off] / d[off].mean()          # ordered pairs
    e = F.normalize(x[None] - x[:, None], dim=2)      # e[j, i] points from j to i
    cos = e @ e.transpose(1, 2)            # [middle, end, end]
    keep = off[:, :, None] & off[:, None, :] & off[None]
    return dist, cos[keep]

teacher, student = torch.randn(6, 16), torch.randn(6, 8)
(t_d, t_a), (s_d, s_a) = relations(teacher), relations(student)
loss = F.huber_loss(s_d, t_d) + F.huber_loss(s_a, t_a)
print(loss)"""
exec(sample)
assert len(t_d) == 30 and len(t_a) == 6 * 5 * 4


def tri(points, ox, oy, scale, color):
    xy = [(ox + scale * x, oy - scale * y) for x, y in points]
    path = " ".join(f"{x:.1f},{y:.1f}" for x, y in xy)
    return f'<polygon points="{path}" fill="none" stroke="{color}" stroke-width="2"/>', xy


body = ""
for points, ox, oy, scale, color, title, values in [
    (T.tolist(), 40, 120, 22, "#1a1a1a", "teacher", t),
    ([[0, 0], [4, 0], [0, 3]], 205, 120, 30, "#2563b0", "similar: larger copy", t),
    (shear.tolist(), 40, 265, 22, "#c2571a", "sheared", h),
]:
    shape, xy = tri(points, ox, oy, scale, color)
    body += shape + text(ox, oy + 36, title, "start")
    for n, (x, y) in enumerate(xy):
        dx, dy, anchor = [(-4, 16, "end"), (4, 16, "start"), (0, -6, "middle")][n]
        body += text(f"{x + dx:.1f}", f"{y + dy:.1f}", f"{values[2][n].item():.2f}", anchor)
body += text(190, 200, "Numbers at the corners", "start")
body += text(190, 218, "are cosines of angles.", "start")
body += text(190, 246, "Sides / mean side", "start")
body += text(190, 264, "teacher 1.00 0.75 1.25", "start")
body += text(190, 282, "sheared 1.07 0.89 1.04", "start")
figure("triangles.svg", 312, body)

print("relational ok")
