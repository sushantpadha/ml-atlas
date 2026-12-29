# Checks the task's fixtures and figure only. It does not implement A0.
import sys
from pathlib import Path
import torch
from torch import nn

interface = """import torch
from torch import nn


class SelfAttention(nn.Module):
    def __init__(self, d, h):
        super().__init__()
        raise NotImplementedError

    def forward(self, x):  # x: [B, N, d] -> output [B, N, d], weights [B, h, N, N]
        raise NotImplementedError


class Block(nn.Module):
    def __init__(self, d, h):
        super().__init__()
        raise NotImplementedError

    def forward(self, x):  # [B, N, d] -> [B, N, d]
        raise NotImplementedError"""
exec(interface)

sample = """import torch

torch.manual_seed(0)
x = torch.randn(2, 5, 12, dtype=torch.float64)  # [B, N, d]
reference = torch.nn.MultiheadAttention(12, 3, dropout=0.0, batch_first=True, dtype=torch.float64)
with torch.no_grad():
    output, weights = reference(x, x, x, need_weights=True, average_attn_weights=False)
print(output.shape, weights.shape)"""
scope = {}
exec(sample, scope)
assert scope["output"].shape == (2, 5, 12) and scope["weights"].shape == (2, 3, 5, 5)
with torch.no_grad():
    averaged = scope["reference"](scope["x"], scope["x"], scope["x"])[1]
torch.testing.assert_close(averaged, scope["weights"].mean(1))

# Exchanging heads changes the per-head tensor and leaves its mean alone.
heads = scope["weights"]
swapped = heads[:, [1, 0, 2]]
assert not torch.allclose(heads, swapped)
torch.testing.assert_close(heads.mean(1), swapped.mean(1))

parts = []
for i, (name, shape) in enumerate([("per-head weights A", "B x h x N x N"), ("attention output", "B x N x d"),
                                   ("first residual u", "B x N x d"), ("second residual y", "B x N x d")]):
    y = 10 + 90 * i
    parts.append(f'<rect x="30" y="{y}" width="300" height="68" rx="6" fill="none" stroke="#555"/>')
    parts.append(f'<text x="180" y="{y + 22}" text-anchor="middle">{name}, {shape}</text>')
    parts.append(f'<text x="48" y="{y + 50}">max |difference| =</text><path d="M170 {y + 52}H312" stroke="#1a1a1a"/>')
    if i < 3:
        parts.append(f'<path d="M180 {y + 70}v16m-5 -6l5 6l5 -6" fill="none" stroke="#555"/>')
svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 358" font-family="sans-serif" font-size="13" '
       f'fill="#1a1a1a"><rect width="360" height="358" fill="#fff"/>{"".join(parts)}</svg>\n')
path = Path("public/figures/a0/checkpoints.svg")
if "--figures" in sys.argv:
    path.write_text(svg)
assert path.read_text() == svg, f"rerun with --figures: {path}"
# Without batch_first the same module attends across examples and keeps the output shape.
mixed = nn.MultiheadAttention(12, 3, dropout=0.0, dtype=torch.float64)
mixed.load_state_dict(scope["reference"].state_dict())
with torch.no_grad():
    wrong, wrong_weights = mixed(scope["x"], scope["x"], scope["x"], average_attn_weights=False)
assert wrong.shape == scope["output"].shape and not torch.allclose(wrong, scope["output"])
assert wrong_weights.shape == (5, 3, 2, 2)
print("a0 ok")
