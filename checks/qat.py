import sys
from pathlib import Path
import torch

torch.manual_seed(0)
s, Q = 0.25, 7


def fake(v, scale=s):
    """Symmetric quantise-dequantise with a straight-through backward pass."""
    rounded = scale * torch.round(v.detach().clamp(-Q * scale, Q * scale) / scale)
    inside = (v.detach().abs() <= Q * scale).to(v.dtype)  # endpoints included
    return rounded + (v - v.detach()) * inside


# Surrogate gradient: one inside the interval (endpoints included), zero outside.
for value, want in ((0.3, 1), (1.75, 1), (-1.75, 1), (1.8, 0), (-2.0, 0)):
    v = torch.tensor(value, dtype=torch.double)
    v = v.requires_grad_()
    fake(v).backward()
    assert v.grad.item() == want, (value, v.grad)

# The staircase has average slope one across a gap.
for left in (-0.6, 0.1, 0.33):
    ends = [fake(torch.tensor(left + k * s, dtype=torch.double)).item() for k in (0, 1)]
    assert abs((ends[1] - ends[0]) / s - 1) < 1e-12

# Nagel et al., Tables 6 and 10, W4A8 per tensor.
assert round(69.76 - 68.62, 2) == 1.14 and round(70.17 - 69.21, 2) == 0.96

# Latent trajectory.
w = torch.tensor(0.30, dtype=torch.double, requires_grad=True)
eta, target = 0.2, 0.6
trace = []
for step in range(40):
    used = fake(w)
    trace.append((w.item(), used.item()))
    (0.5 * (used - target) ** 2).backward()
    with torch.no_grad():
        w -= eta * w.grad
    w.grad = None
for step, (latent, used) in enumerate(trace[:8]):
    print(step, round(latent, 3), used)
assert [round(a, 2) for a, _ in trace[:5]] == [0.30, 0.37, 0.44, 0.46, 0.48]
assert [u for _, u in trace[:3]] == [0.25, 0.25, 0.5]
tail = trace[20:]
assert {u for _, u in tail} == {0.5, 0.75}
assert all(0.59 < a < 0.66 for a, _ in tail)
share = sum(u == 0.75 for _, u in trace[20:40]) / 20
assert abs(share - 0.4) < 0.11, share

# Export check: integer kernel against fake quantisation on the same inputs.
x = torch.randint(-127, 128, (256, 64))
W = torch.randint(-127, 128, (64, 32))
s1, s2 = 0.013, 0.0041
s3 = (x.double() @ W.double()).abs().max().item() * s1 * s2 / 127
acc = x.to(torch.int64) @ W.to(torch.int64)
assert acc.abs().max() < 2**31
M = s1 * s2 / s3
M0 = round(M * 2**31)
integer = ((acc * M0 + (1 << 30)) >> 31).clamp(-127, 127)
simulated = torch.clamp(torch.round(((x * s1).float() @ (W * s2).float()) / s3), -127, 127).long()
diff = (integer - simulated).abs()
print("mismatches", int((diff > 0).sum()), "of", diff.numel(), "max", int(diff.max()))
assert diff.max() <= 1 and (diff > 0).float().mean() < 0.01
# A dropped output quantiser leaves off-grid values, up to half a step away.
raw = ((x * s1).double() @ (W * s2).double()) / s3
assert 0.45 < (raw.clamp(-127, 127) - integer).abs().max() <= 0.5 + 1e-6


def figure():
    X = lambda v: 50 + 300 * (v - 0.2) / 0.65
    body = ""

    def axes(top, bottom, label):
        return (f'<path d="M50 {bottom}H350M50 {bottom}V{top}" stroke="#888" fill="none"/>'
                f'<text x="8" y="{top - 8}">{label}</text>')

    Ya = lambda u: 110 - 100 * (u - 0.2)
    body += axes(30, 110, "Forward value (staircase)")
    edges = [0.2, 0.375, 0.625, 0.85]
    for (a, b), u in zip(zip(edges, edges[1:]), (0.25, 0.5, 0.75)):
        body += f'<path d="M{X(a):.1f} {Ya(u):.1f}H{X(b):.1f}" stroke="#2563b0" stroke-width="2.5"/>'
        body += f'<text x="43" y="{Ya(u) + 4:.1f}" text-anchor="end">{u:g}</text>'
    body += axes(150, 190, "Surrogate derivative")
    body += f'<path d="M50 160H350" stroke="#c2620a" stroke-width="2.5"/><text x="43" y="164" text-anchor="end">1</text>'
    body += f'<path d="M50 190H350" stroke="#888" stroke-dasharray="3 3"/><text x="43" y="194" text-anchor="end">0</text>'
    body += '<text x="140" y="182" fill="#888">true derivative (dashed)</text>'
    Yc = lambda k: 230 + 8 * k
    body += axes(230, 350, "Latent weight by step (step 0 at top)")
    pts = " ".join(f"{X(a):.1f},{Yc(k):.1f}" for k, (a, _) in enumerate(trace[:16]))
    body += f'<polyline points="{pts}" fill="none" stroke="#1a1a1a"/>'
    for k, (a, _) in enumerate(trace[:16]):
        body += f'<circle cx="{X(a):.1f}" cy="{Yc(k):.1f}" r="2.5"/>'
    for k in (0, 5, 10, 15):
        body += f'<text x="43" y="{Yc(k) + 4:.1f}" text-anchor="end">{k}</text>'
    for edge in (0.375, 0.625):
        body += f'<path d="M{X(edge):.1f} 30V350" stroke="#888" stroke-dasharray="6 4"/>'
    for v in (0.25, 0.375, 0.5, 0.625, 0.75):
        body += f'<text x="{X(v):.1f}" y="368" text-anchor="middle">{v:g}</text>'
    body += f'<path d="M{X(0.6):.1f} 230V350" stroke="#c2620a" stroke-width="1"/><text x="{X(0.6) - 4:.1f}" y="345" text-anchor="end" fill="#c2620a">target 0.6</text>'
    body += '<text x="200" y="388" text-anchor="middle">Latent weight w</text>'
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 398" font-family="sans-serif" font-size="13" '
            f'fill="#1a1a1a"><rect width="360" height="398" fill="#fff"/>{body}</svg>\n')


path = Path("public/figures/qat/staircase.svg")
svg = figure()
if "--figures" in sys.argv:
    path.write_text(svg)
assert path.read_text() == svg, f"rerun with --figures: {path}"
print("qat ok")
