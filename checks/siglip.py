import math
import sys
from pathlib import Path
import torch
import torch.nn.functional as F

torch.set_default_dtype(torch.float64)


def figure(name, height, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {height}" font-family="sans-serif" '
           f'font-size="13" fill="#1a1a1a"><rect width="360" height="{height}" fill="#fff"/>{body}</svg>\n')
    path = Path("public/figures/siglip") / name
    if "--figures" in sys.argv:
        path.write_text(svg)
    assert path.read_text() == svg, f"rerun with --figures: {path}"


torch.manual_seed(0)
B = 6
a = torch.randn(B, B, requires_grad=True)
z = 2 * torch.eye(B) - 1
loss = F.softplus(-z * a).sum() / B
loss.backward()
torch.testing.assert_close(a.grad, (torch.sigmoid(a) - torch.eye(B)) / B)

for n in (8, 8192):
    b = -math.log(n - 1)
    assert abs(1 / (1 + math.exp(-b)) - 1 / n) < 1e-12
    row = lambda x: F.softplus(torch.tensor(-x)).item() + (n - 1) * F.softplus(torch.tensor(x)).item()
    assert row(b) < row(b - 0.01) and row(b) < row(b + 0.01)
    print(n, b, row(b), n * math.log(2))
    if n == 8192:
        assert abs(b + 9.01) < 5e-3 and abs(row(b) - 10.01) < 0.01 and abs(n * math.log(2) - 5678) < 1
assert abs(math.exp(10) + 1 - 22027) < 1

# Chunked sum equals the full sum, two devices with two pairs each.
exec('''
import torch
import torch.nn.functional as F

B, D, d = 4, 2, 3
b_local = B // D
x = F.normalize(torch.randn(B, d, dtype=torch.double), dim=1)
y = F.normalize(torch.randn(B, d, dtype=torch.double), dim=1)
scale, bias = 10.0, -10.0

def chunk_sum(xs, ys, positive):
    a = scale * xs @ ys.T + bias                  # [b_local, b_local]
    z = 2 * positive - 1
    return F.softplus(-z * a).sum()

total = 0.0
for shift in range(D):
    for device in range(D):
        other = (device + shift) % D
        xs = x[device * b_local:(device + 1) * b_local]
        ys = y[other * b_local:(other + 1) * b_local]
        positive = torch.eye(b_local, dtype=torch.double) if shift == 0 else torch.zeros(b_local, b_local, dtype=torch.double)
        total += chunk_sum(xs, ys, positive)
full = chunk_sum(x, y, torch.eye(B, dtype=torch.double))
torch.testing.assert_close(total / B, full / B)
''', {})


def grid(x0, y0, texts):
    out = ""
    for i, t in enumerate(texts):
        for j in range(2):
            mine = (i, j)
            pos = t == ("T1", "T2")[j] or t == ("T3", "T4")[j]
            out += f'<rect x="{x0 + 34 * j}" y="{y0 + 28 * i}" width="34" height="28" fill="{"#cfe0f5" if pos else "#fff"}" stroke="#666"/>'
            out += f'<text x="{x0 + 34 * j + 17}" y="{y0 + 28 * i + 19}" text-anchor="middle">{"+" if pos else "−"}</text>'
        out += f'<text x="{x0 - 8}" y="{y0 + 28 * i + 19}" text-anchor="end">{t}</text>'
    return out


body = ""
for step, (title, t0, t1) in enumerate((("Step 1: each device scores its own texts", ("T1", "T2"), ("T3", "T4")),
                                         ("Step 2: the text blocks are swapped", ("T3", "T4"), ("T1", "T2")))):
    y0 = 14 + 160 * step
    body += f'<text x="8" y="{y0}">{title}</text>'
    for dev, (x0, texts, images, pos_base) in enumerate(((60, t0, ("I1", "I2"), 0), (240, t1, ("I3", "I4"), 2))):
        body += f'<text x="{x0 + 34}" y="{y0 + 22}" text-anchor="middle">device {dev + 1}</text>'
        for j in range(2):
            body += f'<text x="{x0 + 34 * j + 17}" y="{y0 + 40}" text-anchor="middle">{images[j]}</text>'
        for i, t in enumerate(texts):
            body += f'<text x="{x0 - 8}" y="{y0 + 66 + 28 * i}" text-anchor="end">{t}</text>'
            for j in range(2):
                pos = t[1] == images[j][1]
                body += f'<rect x="{x0 + 34 * j}" y="{y0 + 47 + 28 * i}" width="34" height="28" fill="{"#cfe0f5" if pos else "#fff"}" stroke="#666"/>'
                body += f'<text x="{x0 + 34 * j + 17}" y="{y0 + 66 + 28 * i}" text-anchor="middle">{"+" if pos else "−"}</text>'
        body += f'<text x="{x0 + 34}" y="{y0 + 122}" text-anchor="middle">add to scalar {dev + 1}</text>'
    if step == 0:
        body += f'<path d="M140 {y0 + 140}L220 {y0 + 140}" stroke="#555"/><text x="180" y="{y0 + 136}" text-anchor="middle" fill="#555">swap texts</text>'
body += '<text x="180" y="340" text-anchor="middle">loss = (scalar 1 + scalar 2) / 4</text>'
figure("chunks.svg", 350, body)
torch.set_default_dtype(torch.float32)  # later scripts share this process
print("siglip ok")

ratio = torch.tensor([0.2, 1., 6.], dtype=torch.double)
torch.testing.assert_close((ratio.log() - math.log(7)).sigmoid(), ratio / (ratio + 7))
assert 2 * 32768**2 / 256 / (32768 / 256)**2 == 512
