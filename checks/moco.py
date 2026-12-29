import sys
from pathlib import Path
import torch
import torch.nn.functional as F

m = 0.9
query = [1.0, 2.0, 3.0]  # query parameter after each of three updates
key = 0.0
for theta in query:
    key = m * key + (1 - m) * theta
closed = m ** 3 * 0.0 + (1 - m) * sum(m ** (3 - i) * q for i, q in enumerate(query, 1))
assert abs(key - closed) < 1e-12
two = 0.0
for theta in (1.0, 2.0):
    two = m * two + (1 - m) * theta
assert abs(two - 0.29) < 1e-12

assert 65536 * 128 == 8_388_608 and 8_388_608 * 4 / 2 ** 20 == 32 and 65536 // 256 == 256
assert [round(v ** 256, 3) for v in (0.99, 0.999)] == [0.076, 0.774]

# FIFO with K=8, B=2: a batch is read for exactly K/B steps.
queue, seen = [], []
for step in range(12):
    seen.append([step - b for b in queue])
    queue = (queue + [step] * 2)[-8:]
assert seen[-1] == [4, 4, 3, 3, 2, 2, 1, 1]

sample = """import copy
import torch
import torch.nn.functional as F

torch.manual_seed(0)
B, K, d, m, tau = 2, 8, 4, 0.999, 0.07
f_q = torch.nn.Linear(5, d)
f_k = copy.deepcopy(f_q).requires_grad_(False)
opt = torch.optim.SGD(f_q.parameters(), lr=0.1)
queue = F.normalize(torch.randn(K, d), dim=1)        # [K, d], no graph

for step in range(2):
    x_q, x_k = torch.randn(B, 5), torch.randn(B, 5)  # stand-ins for two views
    q = F.normalize(f_q(x_q), dim=1)                 # [B, d]
    with torch.no_grad():
        k = F.normalize(f_k(x_k), dim=1)             # [B, d]
    logits = torch.cat([(q * k).sum(1, keepdim=True), q @ queue.T], 1) / tau
    loss = F.cross_entropy(logits, torch.zeros(B, dtype=torch.long))  # [B, 1+K]
    opt.zero_grad()
    loss.backward()
    opt.step()
    with torch.no_grad():
        for pk, pq in zip(f_k.parameters(), f_q.parameters()):
            pk.mul_(m).add_(pq, alpha=1 - m)
    queue = torch.cat([queue[B:], k])                # oldest B leave
    print(step, loss.item())"""
exec(sample)


def figure(name, height, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {height}" font-family="sans-serif" '
           f'font-size="13" fill="#1a1a1a"><rect width="360" height="{height}" fill="#fff"/>{body}</svg>\n')
    path = Path("public/figures/moco") / name
    if "--figures" in sys.argv:
        path.write_text(svg)
    assert path.read_text() == svg, f"rerun with --figures: {path}"


fill = {-4: "#eee", -3: "#d9d9d9", -2: "#c4c4c4", -1: "#b0b0b0", 0: "#8fb6e8", 1: "#f0b37a"}
body = ""
rows = (("Read at step t", range(-4, 0), 0), ("Read at step t+1", range(-3, 1), 1), ("Read at step t+2", range(-2, 2), 2))
for r, (title, batches, offset) in enumerate(rows):
    top = 24 + 72 * r
    body += f'<text x="20" y="{top - 8}">{title}</text>'
    slots = [b for b in batches for _ in range(2)]
    for i, b in enumerate(slots):
        label = "t" if b == 0 else f"t{b:+d}"
        body += f'<rect x="{20 + 40 * i}" y="{top}" width="40" height="26" fill="{fill[b]}" stroke="#555"/>'
        body += f'<text x="{40 + 40 * i}" y="{top + 18}" text-anchor="middle">{label}</text>'
        body += f'<text x="{40 + 40 * i}" y="{top + 42}" text-anchor="middle">age {offset - b}</text>'
figure("queue.svg", 222, body)
print("moco ok")

assert round(0.999**256, 2) == 0.77 and round(0.9**256 * 1e12, 1) == 1.9
query_vec = torch.randn(4, dtype=torch.double, requires_grad=True)
keys = torch.randn(9, 4, dtype=torch.double)
scores = keys @ query_vec / 0.07
objective = scores.logsumexp(0) - scores[0]
torch.testing.assert_close(torch.autograd.grad(objective, query_vec)[0],
                           (scores.softmax(0) @ keys - keys[0]) / 0.07)
