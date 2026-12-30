import sys
from pathlib import Path
import torch

f16, f32 = torch.float16, torch.float32


def t(v, d=f16):
    return torch.tensor(v, dtype=d)


def after(v, direction, d=f16):
    return torch.nextafter(t(v, d), t(direction, d)).item()


# Spacing is 2^(e-f) inside one binade.
for e in (-14, -3, 0, 7, 15):
    assert after(2.0**e, float("inf")) - 2.0**e == 2.0 ** (e - 10)
assert after(1, float("inf")) - 1 == 2**-10 and 1 - after(1, 0) == 2**-11
assert torch.finfo(f16).max == 2**15 * (2 - 2**-10) == 65504
assert torch.finfo(f16).tiny == 2**-14
assert after(0, 1) == 2**-24 and after(2**-24, 1) == 2**-23
assert torch.finfo(f32).tiny == 2**-126

# 1e-4 is stored with small relative error, yet vanishes next to 1.
assert abs(t(1e-4).item() / 1e-4 - 1) < 2**-10 and (t(1.0) + t(1e-4)).item() == 1
codes = torch.arange(256, dtype=torch.double)
assert abs((codes * (3 / 255)).max().item() - 3) < 1e-12

# One update, then four.
u = 2**-12
assert t(1 + u).item() == 1
assert t(1 + 2 * u).item() == 1  # tie, to even
assert t(1 - u).item() == 1  # tie, to even
assert t(1 - 1.01 * u, f16).item() == 1 - 2**-11
half, full = t(1.0), t(1.0, f32)
for _ in range(4):
    half += u
    full += u
assert half.item() == 1 and full.item() == 1 + 2**-10 and full.to(f16).item() == 1 + 2**-10

assert t(2**-25).item() == 0
assert t(1.5 * 2**-25).item() == 2**-24

# Figure: the FP16 grid on both sides of one.
lo, hi = 1 - 4 * 2**-11, 1 + 3 * 2**-10
X = lambda v: 20 + 320 * (v - lo) / (hi - lo)
body = f'<path d="M20 80H340" stroke="#888"/>'
ticks = [1 - k * 2**-11 for k in range(5)] + [1 + k * 2**-10 for k in range(1, 4)]
for v in ticks:
    assert t(v).item() == v
    body += f'<path d="M{X(v):.1f} 70V90" stroke="{"#2563b0" if v < 1 else "#c2620a"}" stroke-width="2"/>'
body += f'<path d="M{X(1):.1f} 62V98" stroke="#1a1a1a" stroke-width="3"/>'
body += f'<text x="{X(1):.1f}" y="114" text-anchor="middle">1</text>'
body += f'<text x="{X(1 - 2**-9):.1f}" y="114" text-anchor="start">1 - 2^-9</text>'
body += f'<text x="{X(1 + 2**-9):.1f}" y="114" text-anchor="middle">1 + 2^-9</text>'
body += f'<circle cx="{X(1 + u):.1f}" cy="80" r="5" fill="#1a1a1a"/>'
body += f'<path d="M{X(1 + u):.1f} 74C{X(1 + u):.1f} 42 {X(1):.1f} 42 {X(1):.1f} 60" fill="none" stroke="#1a1a1a"/>'
body += f'<text x="{X(1 + u) - 4:.1f}" y="40">1 + 2^-12 rounds to 1</text>'
body += '<text x="20" y="140" fill="#2563b0">below 1: gap 2^-11</text>'
body += '<text x="340" y="140" text-anchor="end" fill="#c2620a">above 1: gap 2^-10</text>'
body += '<text x="20" y="18">Every FP16 number near 1</text>'
svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 150" font-family="sans-serif" '
       f'font-size="13" fill="#1a1a1a"><rect width="360" height="150" fill="#fff"/>{body}</svg>\n')
path = Path("public/figures/formats/grid-at-one.svg")
if "--figures" in sys.argv:
    path.write_text(svg)
assert path.read_text() == svg, f"rerun with --figures: {path}"
print("formats ok")

# BFloat16 keeps 7 fraction bits and the FP32 exponent range.
assert torch.tensor(1 + 2**-9, dtype=torch.bfloat16).item() == 1
assert torch.tensor(1 + 2**-9, dtype=torch.float16).item() == 1 + 2**-9
assert torch.tensor(1e-30, dtype=torch.bfloat16).item() > 0
assert torch.tensor(1e-30, dtype=torch.float16).item() == 0
