import math
import sys
from pathlib import Path
import torch

d = torch.double
teachers = {"A": torch.tensor([5., 2., 0.], dtype=d), "B": torch.tensor([5., 0., 2.], dtype=d)}
probs = {(n, T): torch.softmax(v / T, 0) for n, v in teachers.items() for T in (1, 4, 20)}
rows = {
    1: ([0.9465, 0.0471, 0.0064], 0.054, 0.041, 7.39),
    4: ([0.5685, 0.2686, 0.1629], 0.431, 0.106, 1.65),
    20: ([0.3789, 0.3261, 0.2951], 0.621, 0.031, 1.11),
}
for T, (expected, mass, gap, ratio) in rows.items():
    p = probs["A", T]
    assert [round(value, 4) for value in p.tolist()] == expected
    assert round(1 - p[0].item(), 3) == mass
    assert round((p[1] - p[2]).item(), 3) == gap
    assert round((p[1] / p[2]).item(), 2) == ratio
    torch.testing.assert_close(probs["B", T], p[[0, 2, 1]])

# log(p_i / p_j) = (v_i - v_j) / T
for (n, T), p in probs.items():
    v = teachers[n]
    torch.testing.assert_close(p.log()[:, None] - p.log()[None, :], (v[:, None] - v[None, :]) / T)

def divergence(p, q):
    return (p * (p.log() - q.log())).sum()


# The fixed student in the chapter has logits (3, 1, 0).
v = teachers["A"]
z = torch.tensor([3., 1., 0.], dtype=d)
p = probs["A", 4]
logq = torch.log_softmax(z / 4, 0)
q = logq.exp()
ce = -(p * logq).sum()
entropy = -(p * p.log()).sum()
kl = divergence(p, q)
torch.testing.assert_close(ce, entropy + kl)
assert [round(value, 4) for value in q.tolist()] == [0.4810, 0.2918, 0.2272]
assert round(ce.item(), 4) == 0.9883
assert round(entropy.item(), 4) == 0.9697
assert round(kl.item(), 6) == 0.018579
torch.testing.assert_close(-(p * torch.log_softmax((v + 3) / 4, 0)).sum(), entropy)
assert [round(100 * (1 - probs["A", T][0].item())) for T in (1, 4)] == [5, 43]
for T in (1, 4, 20):
    torch.testing.assert_close(torch.softmax((v + 3) / T, 0), probs["A", T])

for T, residual, conditional in [(1, 0.01754, 0.328), (4, 0.01307, 0.030)]:
    target = probs["A", T]
    mass = 1 - target[0]
    gap = T * (2 * target[0] / mass).log()
    tied = torch.stack((gap, gap * 0, gap * 0)).div(T).softmax(0)
    torch.testing.assert_close(tied[0], target[0])
    conditional_kl = divergence(target[1:] / mass, tied[1:] / mass)
    assert round(conditional_kl.item(), 3) == conditional
    torch.testing.assert_close(divergence(target, tied), mass * conditional_kl)
    for teacher in teachers:
        assert round(divergence(probs[teacher, T], tied).item(), 5) == residual

for y, rest, expected in [
    (0, [1, 2], (0.01535, 0.431, 0.00748, 0.01858)),
    (1, [0, 2], (0.00132, 0.731, 0.02359, 0.01858)),
]:
    mass = 1 - p[y]
    binary = divergence(torch.stack((p[y], mass)), torch.stack((q[y], 1 - q[y])))
    conditional = divergence(p[rest] / mass, q[rest] / (1 - q[y]))
    total = binary + mass * conditional
    torch.testing.assert_close(total, kl)
    assert (round(binary.item(), 5), round(mass.item(), 3),
            round(conditional.item(), 5), round(total.item(), 5)) == expected


def covariance(probabilities):
    return probabilities.diag() - probabilities.outer(probabilities)


# Integrate both expressions in (4) using composite Simpson quadrature.
delta = z - v
centered_delta = delta - delta.mean()
limit = centered_delta.square().sum() / (2 * len(v))
logit_range = max(v.max() - v.min(), z.max() - z.min()).item()
steps = 512
segment = torch.linspace(0, 1, steps + 1, dtype=d)
weights = torch.ones_like(segment)
weights[1:-1:2] = 4
weights[2:-1:2] = 2
weights /= 3 * steps
for T in (1, 4, 20):
    u = ((v + segment[:, None] * delta) / T).softmax(1)
    kd = u * (delta - (u @ delta)[:, None])
    scaled_kl = T**2 * divergence(probs["A", T], (z / T).softmax(0))
    torch.testing.assert_close(weights @ kd, T * (u[-1] - u[0]), atol=1e-9, rtol=0)
    torch.testing.assert_close((weights * (1 - segment)) @ (kd @ delta), scaled_kl, atol=1e-9, rtol=0)
    assert math.exp(-logit_range / T) * limit <= scaled_kl <= math.exp(logit_range / T) * limit

T = 10_000
high_p, high_q = (v / T).softmax(0), (z / T).softmax(0)
torch.testing.assert_close(T**2 * divergence(high_p, high_q), limit, atol=5e-5, rtol=0)
torch.testing.assert_close(T * (high_q - high_p), centered_delta / len(v), atol=5e-5, rtol=0)

# Solve (7) with the third logit fixed to remove the common shift.
label = torch.tensor([0., 0., 1.], dtype=d)
for T, expected, winner in [
    (1, [0.473, 0.024, 0.503], 2),
    (4, [0.627, 0.082, 0.291], 0),
]:
    student = torch.zeros_like(v)
    for _ in range(8):
        unit = student.softmax(0)
        softened = (student / T).softmax(0)
        gradient = T * (softened - probs["A", T]) + unit - label
        hessian = covariance(softened) + covariance(unit)
        student[:2] -= torch.linalg.solve(hessian[:2, :2], gradient[:2])
    unit = student.softmax(0)
    gradient = T * ((student / T).softmax(0) - probs["A", T]) + unit - label
    torch.testing.assert_close(gradient, torch.zeros_like(student), atol=1e-10, rtol=0)
    assert [round(value, 3) for value in unit.tolist()] == expected
    assert unit.argmax().item() == winner
    if T == 1:
        torch.testing.assert_close(unit, (probs["A", 1] + label) / 2)


def decoupled_loss(logits, beta):
    student = logits.softmax(0)
    binary = divergence(torch.stack((p[0], 1 - p[0])), torch.stack((student[0], 1 - student[0])))
    conditional = divergence(p[1:] / (1 - p[0]), logits[1:].softmax(0))
    return binary + beta * conditional


logits = torch.tensor([8., 0., 0.], dtype=d)
direction = torch.tensor([0., 1., -1.], dtype=d)
threshold = 1 - p[0]
for offset in (-0.01, 0., 0.01):
    beta = threshold + offset
    hessian = torch.autograd.functional.hessian(lambda logits: decoupled_loss(logits, beta), logits)
    student = logits.softmax(0)
    g = torch.tensor([1., -0.5, -0.5], dtype=d)
    conditional_hessian = torch.zeros_like(hessian)
    conditional_hessian[1:, 1:] = covariance(logits[1:].softmax(0))
    expected = student[0] * (1 - student[0]) * g.outer(g)
    expected += (beta - (student[0] - p[0])) * conditional_hessian
    torch.testing.assert_close(hessian, expected)
    assert (direction @ hessian @ direction > 0).item() == (offset >= 0)
    if offset == 0:
        torch.testing.assert_close(hessian, covariance(student))

# A rank-two transfer set in three dimensions, followed by a full-rank set.
inputs = torch.tensor([[1., 1., 0.], [0., 0., 1.], [1., -1., 0.]], dtype=d)
teacher_weight = torch.tensor([1., -0.5, 0.75], dtype=d)
for count in (2, 3):
    transfer = inputs[:count]
    target = (transfer @ teacher_weight).sigmoid()
    student_weight = torch.zeros_like(teacher_weight)
    for _ in range(400):
        gradient = transfer.T @ ((transfer @ student_weight).sigmoid() - target) / count
        student_weight -= gradient
    expected = transfer.T @ torch.linalg.solve(transfer @ transfer.T, transfer @ teacher_weight)
    torch.testing.assert_close(student_weight, expected, atol=1e-9, rtol=0)
    torch.testing.assert_close(transfer @ student_weight, transfer @ teacher_weight)
    if count == 3:
        torch.testing.assert_close(student_weight, teacher_weight)

# Limits: a unique maximum goes one-hot, a tie splits evenly, high T goes uniform
torch.testing.assert_close(torch.softmax(teachers["A"] / 0.01, 0), torch.tensor([1., 0., 0.], dtype=d))
torch.testing.assert_close(torch.softmax(torch.tensor([5., 5., 0.], dtype=d) / 0.01, 0), torch.tensor([.5, .5, 0.], dtype=d))
torch.testing.assert_close(torch.softmax(teachers["A"] / 1e6, 0), torch.full((3,), 1 / 3, dtype=d), atol=1e-5, rtol=0)

def figure(name, height, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {height}" font-family="sans-serif" '
           f'font-size="13" fill="#1a1a1a"><rect width="360" height="{height}" fill="#fff"/>{body}</svg>\n')
    path = Path("public/figures/soft-labels") / name
    if "--figures" in sys.argv:
        path.write_text(svg)
    assert path.read_text() == svg, f"rerun with --figures: {path}"


def text(x, y, s, anchor="middle", colour="#1a1a1a", size=13):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{colour}" font-size="{size}">{s}</text>'


body = ""
for col, T in enumerate((1, 4)):
    left = 45 + col * 170
    body += text(left + 65, 20, f"T = {T}")
    top = 0.05 if T == 1 else 0.3
    Y = lambda v: 160 - 120 * v / top
    body += f'<path d="M{left} 160H{left + 135}M{left} 160V35" stroke="#888" fill="none"/>'
    body += text(left - 5, 164, "0", "end") + text(left - 5, Y(top) + 4, f"{top:g}", "end")
    for j, cls in enumerate((1, 2)):
        for i, (n, colour) in enumerate((("A", "#2563b0"), ("B", "#c2620a"))):
            v = probs[n, T][cls].item()
            x = left + 10 + j * 65 + i * 26
            body += f'<rect x="{x}" y="{Y(v):.1f}" width="24" height="{160 - Y(v):.1f}" fill="{colour}"/>'
            body += text(x + 12, f"{Y(v) - 4:.1f}", f"{v:.3f}".lstrip("0"), size=11)
        body += text(left + 35 + j * 65, 178, f"class {cls + 1}")
body += '<rect x="80" y="192" width="12" height="12" fill="#2563b0"/>' + text(98, 203, "teacher A", "start")
body += '<rect x="210" y="192" width="12" height="12" fill="#c2620a"/>' + text(228, 203, "teacher B", "start")
figure("wrong-classes.svg", 214, body)
print("soft-labels ok")
