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



def kept(teacher, student):
    step = teacher // student
    return list(range(0, student * step, step))


assert kept(12, 6) == [0, 2, 4, 6, 8, 10]
assert kept(12, 9) == list(range(9))
assert kept(9, 6) == list(range(6))
assert kept(12, 3) == [0, 4, 8]

# Manual head slicing: first h_s heads of each of Q, K, V and the first d_s input columns
dt, ds, dh = 768, 512, 64
w = torch.arange(3 * dt * dt, dtype=d).reshape(3 * dt, dt)
ht, hs = dt // dh, ds // dh
got = w.view(3, ht, dh, dt)[:, :hs, :, :ds].reshape(3 * ds, ds)
for part in range(3):
    torch.testing.assert_close(got[part * ds:(part + 1) * ds], w[part * dt:part * dt + ds, :ds])
# The naive front slice would take 1536 rows that are all from Q and K
assert (3 * ds) > dt
assert (ht, hs) == (12, 8)
blocks = [f"{part}{h}" for part in "QKV" for h in range(ht)][:3 * hs]
assert blocks[hs:2 * hs] == ["Q8", "Q9", "Q10", "Q11", "K0", "K1", "K2", "K3"]
assert blocks[2 * hs:] == [f"K{h}" for h in range(4, 12)]
assert kept(12, 8) == list(range(8))

# Width-512 weights in a block relative to width 768, with f = 4d
block = lambda n: 4 * n * n + 2 * n * 4 * n
print("block ratio", block(ds) / block(dt))
assert abs(block(ds) / block(dt) - 4 / 9) < 1e-12

# LayerNorm on a slice differs from slicing the LayerNorm output
ln = lambda x: (x - x.mean()) / x.var(unbiased=False).sqrt()
x = torch.tensor([3., 1., -1., -3.], dtype=d)
print(ln(x)[:2].tolist(), ln(x[:2]).tolist())
torch.testing.assert_close(ln(x)[:2], torch.tensor([1.342, 0.447], dtype=d), atol=5e-4, rtol=0)
torch.testing.assert_close(ln(x[:2]), torch.tensor([1., -1.], dtype=d))

body = ""
for r, (title, idx) in enumerate((("text depth 12 to 6", kept(12, 6)), ("text depth 12 to 9", kept(12, 9)))):
    top = 22 + r * 58
    body += text(8, top - 6, title, "start", 13)
    for i in range(12):
        keep = i in idx
        body += box(10 + 28 * i, top, 26, 26, "#9cc0ea" if keep else "#eee")
        body += text(23 + 28 * i, top + 18, str(i), colour="#1a1a1a" if keep else "#999")
body += text(8, 148, "image width 768 to 512: one index set on the whole stream", "start", 12)


def bar(x, y, label):
    out = box(x, y, 90, 22, "#9cc0ea") + box(x + 90, y, 45, 22, "#eee", "#555", 1, ' stroke-dasharray="4 3"')
    return out + text(x + 45, y + 15, label) + text(x + 112, y + 15, "cut", size=11, colour="#777")


body += bar(60, 160, "x: first 512") + bar(60, 250, "x + f(x)")
body += box(105, 204, 90, 24, "#fff") + text(150, 220, "f: sliced block")
body += line(150, 182, 150, 204) + line(150, 228, 150, 250)
body += f'<path d="M62 182 L30 182 L30 261 L58 261" fill="none" stroke="#c2620a" stroke-width="2"/>'
body += text(36, 214, "skip", "start", 11, "#c2620a")
body += text(8, 292, "Both sides of the sum keep the same coordinates.", "start", 11)
figure("inheritance", "slices.svg", 302, body)
print("inheritance ok")
