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


kept = [1.0, 0.75, 0.5, 0.25]
removed = [1 - b / a for a, b in zip(kept, kept[1:])]
print(removed)
torch.testing.assert_close(torch.tensor(removed, dtype=d), torch.tensor([1 / 4, 1 / 3, 1 / 2], dtype=d))

# Cost per epoch in units of a full student: teacher share t plus retained fraction r (assumed)
cost = lambda plan, t: sum(n * (t + r) for n, r in plan)
for t in (0, 1 / 3, 1.0):
    one, two = cost([(2, .25)], t), cost([(1, .5), (1, .25)], t)
    print(t, one, two, two / one - 1)
    assert abs(two - one - .25) < 1e-12
assert abs(cost([(1, .5), (1, .25)], 0) / cost([(2, .25)], 0) - 1.5) < 1e-12
# Teacher forward only, backward assumed to cost two forwards: t = 1/3
two, one = cost([(1, .5), (1, .25)], 1 / 3), cost([(2, .25)], 1 / 3)
assert round(two / one - 1, 2) == .21
# Equal-compute control: epochs a one-stage run can afford
assert round(two / (1 / 3 + .25), 1) == 2.4

paper, scripts = 400e6 / 32768, 400e6 / (8 * 1024)
print("steps per epoch", paper, scripts, "mask share", 3000 / paper)
assert round(paper, -2) == 12200 and round(scripts, -2) == 48800
assert round(3000 / paper, 2) == .25 and 32768 == 4 * 8192
assert 6 + 16 + 16 == 38

body = ""
X = lambda e: 40 + e * 8
Y = lambda r: 30 + (1 - r) * 200
for r in (1.0, .75, .5, .25):
    body += line(40, Y(r), 344, Y(r), "#ddd") + text(34, Y(r) + 4, f"{int(100 * r)}%", "end", 11)
for e in (0, 6, 22, 38):
    body += line(X(e), 30, X(e), 190, "#888", 1, ' stroke-dasharray="3 3"') + text(X(e), 206, str(e), size=11)
body += text(192, 222, "epochs (LAION-400M schedule)", size=11)
start = 0
for a, b, end in ((1.0, .75, 6), (.75, .5, 22), (.5, .25, 38)):
    ramp = start + 1.6
    body += line(X(start), Y(a), X(ramp), Y(b), "#0d7377", 3, ' stroke-dasharray="5 2"')
    body += line(X(ramp), Y(b), X(end), Y(b), "#0d7377", 3)
    start = end
body += line(50, 244, 80, 244, "#0d7377", 3, ' stroke-dasharray="5 2"') + text(86, 248, "mask learning (ramp enlarged)", "start", 11)
body += line(50, 262, 80, 262, "#0d7377", 3) + text(86, 266, "recovery: distil the cut model", "start", 11)
body += text(8, 16, "retained parameters", "start", 12)
figure("stages", "schedule.svg", 276, body)
print("stages ok")
