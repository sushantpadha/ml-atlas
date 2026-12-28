import math
import sys
from pathlib import Path
import torch
import torch.nn.functional as F


def figure(name, height, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {height}" font-family="sans-serif" '
           f'font-size="13" fill="#1a1a1a"><rect width="360" height="{height}" fill="#fff"/>{body}</svg>\n')
    path = Path("public/figures/patient") / name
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


def H(p, q):
    return -(p * q.log()).sum().item()


left = torch.tensor([0.9, 0.1], dtype=torch.double)     # teacher on the left crop
right = torch.tensor([0.1, 0.9], dtype=torch.double)    # teacher on the right crop
mean = (left + right) / 2
# Independent teacher view: average loss equals loss against the mean target.
q = torch.tensor([0.7, 0.3], dtype=torch.double)
assert math.isclose((H(left, q) + H(right, q)) / 2, H(mean, q))
assert mean.tolist() == [0.5, 0.5]
grid = torch.linspace(0.001, 0.999, 999, dtype=torch.double)
losses = -(mean[0] * grid.log() + mean[1] * (-grid).log1p())
assert abs(grid[losses.argmin()].item() - 0.5) < 1e-6
assert round(H(left, left), 3) == 0.325 and round(H(mean, mean), 3) == 0.693


def crop(cx, title, target, color):
    out = f'<rect x="{cx}" y="40" width="120" height="100" fill="none" stroke="{color}" stroke-width="3" stroke-dasharray="6 4"/>'
    out += text(cx + 60, 160, title, extra=f'fill="{color}"') + text(cx + 60, 178, target, extra=f'fill="{color}"')
    return out


body = '<rect x="30" y="25" width="300" height="125" fill="#f6f6f6" stroke="#666"/>'
body += '<ellipse cx="100" cy="95" rx="34" ry="22" fill="#b08968"/><circle cx="128" cy="74" r="15" fill="#b08968"/>'
body += '<circle cx="262" cy="95" r="27" fill="#d9534f"/>'
body += text(100, 90, "dog", extra='fill="#fff"') + text(262, 100, "ball", extra='fill="#fff"')
body += crop(48, "crop a", "teacher: dog .9, ball .1", "#2563b0") + crop(200, "crop b", "teacher: dog .1, ball .9", "#c2571a")
body += text(180, 16, "one source image, two disjoint crops")
body += text(10, 206, "Shared view: student on a imitates (.9, .1).", "start")
body += text(10, 226, "Independent: student on a imitates the mean", "start")
body += text(10, 244, "over teacher crops, (.5, .5) if a and b are equally likely.", "start")
figure("crops.svg", 256, body)

print("patient ok")
