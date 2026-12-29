import sys
from pathlib import Path
import torch

d = torch.double
teachers = {"A": torch.tensor([5., 2., 0.], dtype=d), "B": torch.tensor([5., 0., 2.], dtype=d)}
probs = {(n, T): torch.softmax(v / T, 0) for n, v in teachers.items() for T in (1, 4)}
for key, p in probs.items():
    print(key, [round(x, 4) for x in p.tolist()])
torch.testing.assert_close(probs["A", 1], torch.tensor([0.9465, 0.0471, 0.0064], dtype=d), atol=5e-5, rtol=0)
torch.testing.assert_close(probs["A", 4], torch.tensor([0.5685, 0.2686, 0.1629], dtype=d), atol=5e-5, rtol=0)
torch.testing.assert_close(probs["B", 4], probs["A", 4][[0, 2, 1]])

# log(p_i / p_j) = (v_i - v_j) / T
for (n, T), p in probs.items():
    v = teachers[n]
    torch.testing.assert_close(p.log()[:, None] - p.log()[None, :], (v[:, None] - v[None, :]) / T)

# H(p, q) = H(p) + KL(p || q), and the loss at q = p is H(p)
p = probs["A", 4]
z = torch.tensor([1., 0.5, -0.5], dtype=d)
logq = torch.log_softmax(z / 4, 0)
ce = -(p * logq).sum()
entropy = -(p * p.log()).sum()
kl = (p * (p.log() - logq)).sum()
torch.testing.assert_close(ce, entropy + kl)
assert kl > 0
torch.testing.assert_close(-(p * torch.log_softmax((teachers["A"] + 3) / 4, 0)).sum(), entropy)
# Wrong-class mass and gap at both temperatures; an exact match at one T is a match at every T
assert [round(100 * (1 - probs["A", T][0].item())) for T in (1, 4)] == [5, 43]
assert [round((probs["A", T][1] - probs["A", T][2]).item(), 3) for T in (1, 4)] == [0.041, 0.106]
for T in (1, 4, 20):
    torch.testing.assert_close(torch.softmax((teachers["A"] + 3) / T, 0), torch.softmax(teachers["A"] / T, 0))
# hard loss is the same for both teachers
print("hard", -torch.log_softmax(z, 0)[0].item(), "H(p)", entropy.item())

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
