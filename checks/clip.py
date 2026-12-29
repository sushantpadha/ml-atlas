import math
import sys
from pathlib import Path
import torch
import torch.nn.functional as F

torch.set_default_dtype(torch.float64)


def figure(name, height, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {height}" font-family="sans-serif" '
           f'font-size="13" fill="#1a1a1a"><rect width="360" height="{height}" fill="#fff"/>{body}</svg>\n')
    path = Path("public/figures/clip") / name
    if "--figures" in sys.argv:
        path.write_text(svg)
    assert path.read_text() == svg, f"rerun with --figures: {path}"


C = torch.tensor([[.30, .20, .10], [.10, .25, .15], [.28, .05, .20]])  # cosines, image by text
S = 10 * C
row, col = S.softmax(1), S.softmax(0)
loss_i = -row.diag().log().mean()
loss_t = -col.diag().log().mean()
loss = (loss_i + loss_t) / 2
G = (row + col - 2 * torch.eye(3)) / 6
v = S.clone().requires_grad_()
y = torch.arange(3)
((F.cross_entropy(v, y) + F.cross_entropy(v.T, y)) / 2).backward()
torch.testing.assert_close(v.grad, G)
print("row", row, "col", col, "G", G, loss_i, loss_t, loss)
print("cell 3,1", row[2, 0].item(), col[2, 0].item(), G[2, 0].item())
assert abs(row[2, 0].item() - 0.645) < 5e-4 and abs(col[2, 0].item() - 0.419) < 5e-4
assert abs(G[2, 0].item() - 0.177) < 5e-4
assert abs(loss_i.item() - 0.703) < 5e-4 and abs(loss_t.item() - 0.635) < 5e-4

# The cosines are realisable by unit vectors.
gram = torch.eye(6)
gram[:3, 3:], gram[3:, :3] = C, C.T
assert torch.linalg.eigvalsh(gram).min() > 0

# Chain rule through S = e^t U V^T.
torch.manual_seed(0)
U = F.normalize(torch.randn(4, 5), dim=1).requires_grad_()
V = F.normalize(torch.randn(4, 5), dim=1).requires_grad_()
t = torch.tensor(math.log(1 / 0.07), requires_grad=True)
S4 = t.exp() * U @ V.T
y = torch.arange(4)
((F.cross_entropy(S4, y) + F.cross_entropy(S4.T, y)) / 2).backward()
G4 = (S4.softmax(1) + S4.softmax(0) - 2 * torch.eye(4)) / 8
torch.testing.assert_close(U.grad, t.exp() * G4 @ V)
torch.testing.assert_close(V.grad, t.exp() * G4.T @ U)
torch.testing.assert_close(t.grad, (G4 * S4).sum())

# Cost figures.
B, d = 32768, 512
assert B * B == 1_073_741_824 and abs(B * B * d / 1e11 - 5.5) < 0.01 and B * B * 4 == 2**32
assert abs(B * d / 6.1e9 - 0.00275) < 1e-4
assert abs(1 / 0.07 - 14.3) < 0.02

# The sample in the chapter.
exec('''
import torch
import torch.nn.functional as F

B, d_i, d_t, d = 3, 8, 6, 4
image, text = torch.randn(B, d_i), torch.randn(B, d_t)         # pooled features
W_i, W_t = torch.randn(d_i, d), torch.randn(d_t, d)
U = F.normalize(image @ W_i, dim=1)                             # [B, d]
V = F.normalize(text @ W_t, dim=1)                              # [B, d]
log_scale = torch.log(torch.tensor(1 / 0.07))
S = log_scale.exp().clamp(max=100) * U @ V.T                    # [B, B]
target = torch.arange(B)
loss = (F.cross_entropy(S, target) + F.cross_entropy(S.T, target)) / 2
print(loss)
''', {})


def cell(x, y, text, fill="#fff", w=72, h=46):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="#666"/>'
            f'<text x="{x + w / 2}" y="{y + h / 2 + 5}" text-anchor="middle">{text}</text>')


body = '<text x="8" y="16">Logits S, scale 10 times cosine</text>'
for j in range(3):
    body += cell(100 + 74 * j, 28, f"text {j + 1}", "#eee", h=30)
for i in range(3):
    body += cell(14, 62 + 48 * i, f"image {i + 1}", "#eee", w=80)
    for j in range(3):
        fill = "#cfe0f5" if i == j else ("#fde3c2" if (i, j) == (2, 0) else "#fff")
        body += cell(100 + 74 * j, 62 + 48 * i, f"{S[i, j].item():g}", fill)
body += '<path d="M136 204V228" stroke="#1a1a1a"/>'
body += f'<text x="14" y="244">Cell (image 3, text 1), logit 2.8, not a pair</text>'
body += f'<text x="14" y="266">among the texts for image 3: {row[2, 0].item():.3f}</text>'
body += f'<text x="14" y="288">among the images for text 1: {col[2, 0].item():.3f}</text>'
body += '<text x="14" y="312" fill="#555">Blue cells are the pairs from the data.</text>'
figure("grid.svg", 322, body)
torch.set_default_dtype(torch.float32)  # later scripts share this process
print("clip ok")

shifted = S.clone()
shifted[2] += 1
torch.testing.assert_close(shifted.softmax(1), S.softmax(1))
assert S[:, 0].argmax() == 0 and shifted[:, 0].argmax() == 2
assert 2 * 32768 * 512 / 6.1e9 < 0.01

# Uniform noisy captions give a full-rank PMI matrix. A shared simplex
# represents its optimal scores after subtracting a single constant.
n, noise = 5, 0.1
identity = torch.eye(n, dtype=torch.float64)
uniform = torch.ones_like(identity) / n
pmi = (n * (1 - noise) * identity + noise).log()
contrast = pmi[0, 0] - pmi[0, 1]
simplex = math.sqrt(n / (n - 1)) * (identity - uniform)
scale = contrast * (n - 1) / n
scores = scale * simplex @ simplex.T
torch.testing.assert_close(scores, pmi - pmi.mean())
torch.testing.assert_close(simplex.norm(dim=1), torch.ones_like(simplex[:, 0]))
assert torch.linalg.matrix_rank(pmi) == n
assert torch.linalg.matrix_rank(scores) == n - 1
assert round(contrast.item(), 2) == 3.83 and round(scale.item(), 2) == 3.06
