import sys
from pathlib import Path
import torch

t = lambda *v: torch.tensor(v, dtype=torch.double)
# Positions of the rollout "the ferry EOS". Each pair is (teacher, student).
rollout = [
    (t(.6, .4), t(.7, .3)),            # the, a
    (t(.55, .45, 0), t(.2, .1, .7)),     # boat, ship, ferry
    (t(1, 0), t(.9, .1)),              # EOS, other
]
kl = [torch.xlogy(p, p / q).sum() for p, q in rollout]
loss = sum(kl) / len(kl)
print([v.item() for v in kl], loss.item())
torch.testing.assert_close(torch.stack(kl), t(.0226, 1.2332, .1054), atol=5e-4, rtol=0)
assert abs(loss.item() - .454) < 5e-4
logits = [q.log().requires_grad_() for _, q in rollout]
sum(torch.xlogy(p, p).sum() - (p * z.log_softmax(0)).sum() for (p, _), z in zip(rollout, logits)).div(3).backward()
for (p, q), z in zip(rollout, logits):
    torch.testing.assert_close(z.grad, (q - p) / 3)
torch.testing.assert_close(logits[1].grad, t(-.35 / 3, -.35 / 3, .7 / 3))

# Exact derivative of E_{y~q} D(y) splits into the kept and the omitted term.
z = t(.3, -.2, .5).requires_grad_()
target = t(.2, .5, .3)
D = lambda s: (s.log_softmax(0) - target.log()).abs()
q = z.softmax(0)
full, = torch.autograd.grad((q * D(z)).sum(), z, retain_graph=True)
kept, = torch.autograd.grad((q.detach() * D(z)).sum(), z, retain_graph=True)
dropped, = torch.autograd.grad((q * D(z).detach()).sum(), z)
torch.testing.assert_close(full, kept + dropped)
assert dropped.norm() > 0

# Chance of 100 tokens without a deviation at one percent per token.
assert round(.99 ** 100, 2) == .37


def figure():
    body = '<path d="M28 130L130 70M28 130L130 190M130 70L250 40M130 70L250 100M130 190L250 160M130 190L250 220M130 70L250 130" stroke="#888" fill="none"/>'
    body += '<path d="M28 130L130 190L250 160" stroke="#2563b0" stroke-width="4" fill="none"/>'
    body += '<path d="M28 130L130 70L250 130" stroke="#c2620a" stroke-width="4" stroke-dasharray="7 4" fill="none"/>'
    for x, y in ((28, 130), (130, 70), (130, 190), (250, 40), (250, 100), (250, 160), (250, 220), (250, 130)):
        body += f'<circle cx="{x}" cy="{y}" r="4"/>'
    for x, y in ((28, 130), (130, 70), (250, 130)):
        body += f'<circle cx="{x}" cy="{y}" r="10" fill="none" stroke="#c2620a" stroke-width="2"/>'
    for x, y, text in ((64, 90, "the"), (68, 180, "a"), (175, 45, "boat"), (185, 80, "ship"), (185, 125, "ferry"),
                       (175, 165, "ferry"), (175, 222, "boat")):
        body += f'<text x="{x}" y="{y}">{text}</text>'
    body += '<text x="262" y="134" fill="#c2620a">the ferry</text><text x="262" y="164" fill="#2563b0">a ferry</text>'
    body += '<text x="8" y="20" fill="#c2620a">student rollout, dashed</text>'
    body += '<text x="8" y="240" fill="#2563b0">reference, solid</text><text x="8" y="258">ring: teacher queried on this rollout</text>'
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 268" font-family="sans-serif" font-size="13" '
            f'fill="#1a1a1a"><rect width="360" height="268" fill="#fff"/>{body}</svg>\n')


path = Path("public/figures/on-policy/visited.svg")
if "--figures" in sys.argv:
    path.write_text(figure())
assert path.read_text() == figure(), "rerun with --figures"
print("on-policy ok")
