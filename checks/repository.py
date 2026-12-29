import math
import sys
from pathlib import Path

import torch
import torch.nn.functional as F

torch.manual_seed(0)


def soft_loss(student_img, student_txt, teacher_img, teacher_txt, rank, B, s=50.0, w=1.0, alpha=1.0):
    import torch.nn.functional as F
    # student_*: all G*B rows; teacher_*: all G*B rows, already detached
    own = slice(rank * B, (rank + 1) * B)
    total = 0.0
    for a, k, ta, tk in ((student_img, student_txt, teacher_img, teacher_txt),
                         (student_txt, student_img, teacher_txt, teacher_img)):
        logits = s * a[own] @ k.T
        target = F.softmax(s * ta[own] @ tk.T, dim=-1)
        total = total + 0.5 * w * alpha * F.cross_entropy(logits, target)
    return total


unit = lambda x: F.normalize(x, dim=-1)
G, B, d = 2, 4, 6
si, st = (unit(torch.randn(G * B, d, dtype=torch.double)).requires_grad_() for _ in range(2))
ti, tt = (unit(torch.randn(G * B, d, dtype=torch.double)) for _ in range(2))

# Averaging over the two workers is the mean over all G*B anchor rows.
loss = (soft_loss(si, st, ti, tt, 0, B) + soft_loss(si, st, ti, tt, 1, B)) / 2
whole = 0.5 * sum(
    F.cross_entropy(50 * a @ k.T, F.softmax(50 * ta @ tk.T, -1))
    for a, k, ta, tk in ((si, st, ti, tt), (st, si, tt, ti))
)
torch.testing.assert_close(loss, whole)

# Eq. 1 of the paper sums the two directions, twice the code's average.
equation_one = sum(
    F.cross_entropy(50 * a @ k.T, F.softmax(50 * ta @ tk.T, -1))
    for a, k, ta, tk in ((si, st, ti, tt), (st, si, tt, ti))
)
torch.testing.assert_close(equation_one, 2 * loss)

# Worker 0's loss reaches the student keys of worker 1, not just its own rows.
(grad,) = torch.autograd.grad(soft_loss(si, st, ti, tt, 0, B), st)
assert grad[B:].abs().sum() > 0

# Logit gradient: (q - p) / B, times the weight 0.5 of one direction.
logits = (50 * si[:B] @ st.T).detach().requires_grad_()
p = F.softmax(50 * ti[:B] @ tt.T, -1)
(g,) = torch.autograd.grad(0.5 * F.cross_entropy(logits, p), logits)
torch.testing.assert_close(g, 0.5 * (logits.softmax(-1) - p).detach() / B)

# Identical images and captions, as the synthetic dataset gives.
same = unit(torch.ones(G * B, d, dtype=torch.double)).requires_grad_()
flat = soft_loss(same, same, same.detach(), same.detach(), 0, B)
torch.testing.assert_close(flat.item(), math.log(G * B))
(g,) = torch.autograd.grad(flat, same)
assert g.abs().max() < 1e-12
assert round(math.log(8 * 1024), 3) == 9.011
assert round(1 / 0.07, 1) == 14.3

# Figure: one worker's anchor rows against both workers' keys.
body = ""
for row in range(4):
    for col in range(8):
        fill = "#c9d9f0" if col < 4 else "#e8e8e8"
        body += f'<rect x="{96 + 28 * col}" y="{52 + 22 * row}" width="26" height="20" fill="{fill}" stroke="#555"/>'
body += '<text x="96" y="20">text keys, two workers drawn of 8</text>'
body += '<text x="152" y="42" text-anchor="middle">worker 0 (own)</text>'
body += '<text x="264" y="42" text-anchor="middle">worker 1</text>'
for i, label in enumerate(("image 1", "image 2", "...", "image 1024")):
    body += f'<text x="88" y="{67 + 22 * i}" text-anchor="end">{label}</text>'
body += '<text x="96" y="160">student logits: gradient flows to all keys</text>'
body += '<rect x="96" y="178" width="222" height="44" fill="#fff" stroke="#555" stroke-dasharray="5 4"/>'
body += '<text x="207" y="196" text-anchor="middle">teacher targets, same shape</text>'
body += '<text x="207" y="213" text-anchor="middle">no gradient</text>'
body += '<path d="M60 200H88" stroke="#1a1a1a" fill="none"/><path d="M88 200l-7 -4v8z"/>'
body += '<text x="56" y="204" text-anchor="end">frozen</text>'
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 232" font-family="sans-serif" '
       f'font-size="13" fill="#1a1a1a"><rect width="360" height="232" fill="#fff"/>{body}</svg>\n')
path = Path("public/figures/repository/gather.svg")
if "--figures" in sys.argv:
    path.write_text(svg)
assert path.read_text() == svg, f"rerun with --figures: {path}"
# With the same embeddings and scales as the teacher, the soft loss has no gradient on the logits.
logits = (50 * ti[:B] @ tt.T).detach().requires_grad_()
target = logits.detach().softmax(-1)
matched = F.cross_entropy(logits, target)
(g,) = torch.autograd.grad(matched, logits)
assert g.abs().max() < 1e-12
torch.testing.assert_close(matched, -(target * target.log()).sum(-1).mean())
print("repository ok")
