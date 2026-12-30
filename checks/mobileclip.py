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


# Break-even: n runs must satisfy n (A - R) > C
A, partial, R = 21.1, 4.1, 1.3
print("online/cached", A / R, "partial/cached", partial / R)
assert round(A / R) == 16 and round(partial / R) == 3
assert round(A - R, 1) == 19.8 and round(partial - R, 1) == 2.8
C, a, r = 100.0, 4.1, 1.3  # C is an assumed preprocessing cost in hours
first = next(n for n in range(1, 1000) if n * (a - r) > C)
assert first == 36

# Raw embedding bytes per sample: K teachers, m image views, c captions, width d, 2 bytes (BFloat16)
def per_sample(K, m, c, width, size=2):
    return K * (m + c) * width * size


n = per_sample(2, 30, 6, 768)
print(n, n * 12.8e6 / 1e12)
assert n == 110592 and round(n * 12.8e6 / 1e12, 2) == 1.42
assert round(per_sample(2, 30, 6, 768, 4) * 12.8e6 / 1e12, 2) == 2.83

# Rebuilding rows from cached embeddings: same view, different companions
tau = 0.1
image = torch.tensor([1., 0.], dtype=d)
ang = lambda deg: torch.tensor([torch.cos(torch.tensor(deg * torch.pi / 180, dtype=d)),
                                torch.sin(torch.tensor(deg * torch.pi / 180, dtype=d))])
own = ang(30)
rows = []
for others in ((55, 80), (35, 60)):
    cap = torch.stack([own, *map(ang, others)])
    rows.append(torch.softmax(cap @ image / tau, 0))
    print([round(x, 3) for x in rows[-1].tolist()])
assert [round(x, 3) for x in rows[0].tolist()] == [0.948, 0.051, 0.001]
assert [round(x, 3) for x in rows[1].tolist()] == [0.606, 0.379, 0.016]

body = text(8, 16, "cached: one image view, its teacher embedding, caption embeddings", "start", 11)
body += box(10, 26, 100, 28, "#9cc0ea") + text(60, 44, "view 7 of image")
body += box(120, 26, 110, 28, "#f4d2ae") + text(175, 44, "its own caption")
for k, (label, others, row) in enumerate(zip(("batch 1", "batch 2"), (("cap. X", "cap. Y"), ("cap. Z", "cap. W")), rows)):
    top = 76 + 96 * k
    body += text(8, top, f"{label}: teacher row of view 7", "start", 12)
    for j, (name, v) in enumerate(zip(("own", *others), row.tolist())):
        x = 40 + 100 * j
        h = 44 * v
        body += box(x, top + 58 - h, 60, h, "#2563b0", "#2563b0")
        body += text(x + 30, top + 53 - h, f"{v:.3f}".lstrip("0") if v < 1 else f"{v:.3f}", size=11)
        body += line(x - 4, top + 58, x + 64, top + 58) + text(x + 30, top + 72, name, size=11)
figure("mobileclip", "two-batches.svg", 256, body)
print("mobileclip ok")

# A third teacher adds half of the embedding storage.
assert 3 * (30 + 6) * 768 * 2 == 165888 == 1.5 * 110592
