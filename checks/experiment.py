import sys
from pathlib import Path

import torch
import torch.nn.functional as F

# Teacher: OpenCLIP ViT-B/32, both towers with the token table and the logit scale.
teacher = 87849216 + 63428096 + 1
assert teacher == 151277313
assert (4 * teacher, 2 * teacher) == (605109252, 302554626)

# An example trainable student: 61M image + 29M text blocks + a 25.3M token table.
student = 61_000_000 + 29_000_000 + 49408 * 512
assert round(student / 1e6, 1) == 115.3
assert round(16 * student / 1e9, 2) == 1.84
assert round((16 * student + 4 * teacher) / 1e9, 2) == 2.45
assert 6 * 2**30 == 6442450944


def score_bytes(B, matrices=4, dtype_bytes=4):
    return matrices * B * B * dtype_bytes


assert score_bytes(256, 1) == 256 * 1024
assert score_bytes(256) == 1024**2
assert score_bytes(8192, 1) == 256 * 1024**2


def step_grad(x, y, w, k, B):
    """Accumulate k microbatches of B, each with its own B x B candidates."""
    w = w.clone().requires_grad_()
    for i in range(k):
        a = F.normalize(x[i * B:(i + 1) * B] @ w, dim=-1)
        b = F.normalize(y[i * B:(i + 1) * B], dim=-1)
        logits = 50 * a @ b.T
        loss = F.cross_entropy(logits, torch.arange(B))
        (loss / k).backward()
    return w.grad


torch.manual_seed(0)
x, y = torch.randn(8, 5, dtype=torch.double), torch.randn(8, 3, dtype=torch.double)
w = torch.randn(5, 3, dtype=torch.double)
mean_of_blocks = sum(step_grad(x[i:i + 4], y[i:i + 4], w, 1, 4) for i in (0, 4)) / 2
torch.testing.assert_close(step_grad(x, y, w, 2, 4), mean_of_blocks)
assert not torch.allclose(step_grad(x, y, w, 2, 4), step_grad(x, y, w, 1, 8))

# Figure: worksheet of known and unknown bytes, and k separate B x B grids.
body = '<text x="10" y="18" font-weight="600">One warmed update</text>'
rows = (("student, 16 P", "computed"), ("teacher weights", "computed"), ("activations", "measure ?"),
        ("score matrices", "computed"), ("workspace", "measure ?"))
for i, (name, value) in enumerate(rows):
    y0 = 30 + 28 * i
    dash = ' stroke-dasharray="5 4"' if "?" in value else ""
    body += f'<rect x="10" y="{y0}" width="340" height="24" fill="#fff" stroke="#555"{dash}/>'
    body += f'<text x="18" y="{y0 + 17}">{name}</text><text x="342" y="{y0 + 17}" text-anchor="end">{value}</text>'
body += '<text x="10" y="198">k microbatches, each a B by B grid</text>'
for g, x0 in enumerate((10, 110, 250)):
    for r in range(4):
        for c in range(4):
            fill = "#2563b0" if r == c else "#e8e8e8"
            body += f'<rect x="{x0 + 18 * c}" y="{208 + 18 * r}" width="16" height="16" fill="{fill}"/>'
    body += f'<text x="{x0 + 35}" y="298" text-anchor="middle">{("1", "2", "k")[g]}</text>'
body += '<text x="212" y="248">...</text>'
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 308" font-family="sans-serif" '
       f'font-size="13" fill="#1a1a1a"><rect width="360" height="308" fill="#fff"/>{body}</svg>\n')
path = Path("public/figures/experiment/worksheet.svg")
if "--figures" in sys.argv:
    path.write_text(svg)
assert path.read_text() == svg, f"rerun with --figures: {path}"
print("experiment ok")
