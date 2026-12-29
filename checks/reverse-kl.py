import math
import torch

p = torch.tensor([.49, .02, .49], dtype=torch.double)
candidates = {"spread": [.33, .34, .33], "narrow": [.97, .02, .01]}
expected = {  # forward terms and total, reverse terms and total
    "spread": ((.194, -.057, .194, .331), (-.130, .963, -.130, .702)),
    "narrow": ((-.335, 0, 1.907, 1.572), (.662, 0, -.039, .624)),
}
for name, values in candidates.items():
    q = torch.tensor(values, dtype=torch.double)
    for terms, want in zip((p * (p / q).log(), q * (q / p).log()), expected[name]):
        got = terms.tolist() + [terms.sum().item()]
        print(name, [round(v, 4) for v in got])
        assert all(abs(a - b) < 6e-4 for a, b in zip(got, want)), (name, got)
    entropy = -(q * q.log()).sum()
    torch.testing.assert_close((q * (q / p).log()).sum(), -entropy - (q * p.log()).sum())
    print(name, "entropy", entropy.item(), "teacher cost", -(q * p.log()).sum().item())

# Logit gradients of both divergences, by autograd and in closed form.
z = torch.tensor(candidates["narrow"], dtype=torch.double).log().requires_grad_()
q = z.softmax(0)
forward, = torch.autograd.grad((p * (p / q).log()).sum(), z, retain_graph=True)
reverse_kl = (q * (q / p).log()).sum()
reverse, = torch.autograd.grad(reverse_kl, z, retain_graph=True)
torch.testing.assert_close(forward, (q - p).detach())
torch.testing.assert_close(reverse, (q * ((q / p).log() - reverse_kl)).detach())
assert round(forward[2].item(), 2) == -.48 and round(reverse[2].item(), 3) == -.045
# Unrounded total for the narrow student. The chapter prints .624, see docs/reviews/reverse-kl.md.
assert round(reverse_kl.item(), 6) == .623486

kl = lambda a, b: sum(x * (math.log(x / y) if y else math.inf) for x, y in zip(a, b) if x)
assert kl([.5, .5], [1, 0]) == math.inf and math.isfinite(kl([1, 0], [.5, .5]))
assert kl(p.tolist(), p.tolist()) == 0
print("reverse-kl ok")
