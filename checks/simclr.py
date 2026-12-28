import math
import sys
from pathlib import Path
import torch
import torch.nn.functional as F

degrees = torch.tensor([0., 20., 120., 150., 240., 250.], dtype=torch.double)
z = torch.stack([degrees.deg2rad().cos(), degrees.deg2rad().sin()], 1)
S = z @ z.T / 0.5
S.fill_diagonal_(-torch.inf)
sibling = torch.arange(6) ^ 1
p = S.softmax(1)
rows = -p[torch.arange(6), sibling].log()
print((z @ z.T)[0].tolist(), p[0].tolist(), rows.tolist(), rows.mean().item())
assert [round(v, 2) for v in (z @ z.T)[0].tolist()] == [1.0, 0.94, -0.5, -0.87, -0.5, -0.34]
assert [round(v, 3) for v in p[0].tolist()] == [0.0, 0.822, 0.046, 0.022, 0.046, 0.063], p[0]
assert round(rows[0].item(), 3) == 0.196 and round(rows.mean().item(), 3) == 0.242 and round(math.log(5), 3) == 1.609
torch.testing.assert_close(F.cross_entropy(S, sibling), rows.mean())

# One image: the only candidate is the sibling, so the loss is zero.
one = torch.tensor([[-torch.inf, 0.3], [0.3, -torch.inf]])
assert F.cross_entropy(one, torch.tensor([1, 0])).item() == 0

sample = """import torch
import torch.nn.functional as F

B, d, tau = 3, 4, 0.5
z = F.normalize(torch.randn(2 * B, d), dim=1)     # rows 0,1 are siblings, then 2,3
S = z @ z.T / tau                                 # [2B, 2B]
S.fill_diagonal_(float("-inf"))                   # a view is not its own candidate
target = torch.arange(2 * B) ^ 1                  # 1, 0, 3, 2, 5, 4
loss = F.cross_entropy(S, target)
print(loss)"""
exec(sample)


def figure(name, height, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {height}" font-family="sans-serif" '
           f'font-size="13" fill="#1a1a1a"><rect width="360" height="{height}" fill="#fff"/>{body}</svg>\n')
    path = Path("public/figures/simclr") / name
    if "--figures" in sys.argv:
        path.write_text(svg)
    assert path.read_text() == svg, f"rerun with --figures: {path}"


names = ["1a", "1b", "2a", "2b", "3a", "3b"]
body = '<text x="195" y="18" text-anchor="middle">candidate view</text>'
for i, name in enumerate(names):
    body += f'<text x="{90 + 42 * i}" y="40" text-anchor="middle">{name}</text><text x="52" y="{70 + 34 * i}" text-anchor="end">{name}</text>'
    for j in range(6):
        fill = "#ddd" if i == j else ("#2563b0" if j == i ^ 1 else "#fff")
        body += f'<rect x="{69 + 42 * j}" y="{48 + 34 * i}" width="42" height="34" fill="{fill}" stroke="#777"/>'
        mark = "x" if i == j else ("+" if j == i ^ 1 else "")
        body += f'<text x="{90 + 42 * j}" y="{70 + 34 * i}" text-anchor="middle" fill="{"#fff" if j == i ^ 1 else "#1a1a1a"}">{mark}</text>'
body += '<text x="69" y="272">x  self, removed</text><text x="220" y="272">+  sibling, target</text>'
figure("mask.svg", 285, body)
print("simclr ok")
