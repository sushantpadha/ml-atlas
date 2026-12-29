import math
import sys
from pathlib import Path

# Teacher tree. Every two-word string ends with EOS with probability 1.
first = {"the": 0.6, "a": 0.4}
second = {"the": {"boat": 0.55, "ship": 0.45}, "a": {"ferry": 0.9, "boat": 0.1}}
p = {(a, b): first[a] * second[a][b] for a in first for b in second[a]}
assert math.isclose(sum(p.values()), 1)
for string, value in {("the", "boat"): .33, ("the", "ship"): .27, ("a", "ferry"): .36, ("a", "boat"): .04}.items():
    assert math.isclose(p[string], value)


def beam(width):
    heads = sorted(first, key=first.get, reverse=True)[:width]
    return max(((a, b) for a in heads for b in second[a]), key=p.get)


assert beam(1) == ("the", "boat") and beam(2) == ("a", "ferry") == max(p, key=p.get)


def entropy(d):
    return -sum(v * math.log(v) for v in d.values() if v)


whole = entropy(p)
parts = entropy(first), first["the"] * entropy(second["the"]), first["a"] * entropy(second["a"])
assert math.isclose(whole, sum(parts))
print(whole, parts)

# Factorisation of the expected NLL for an arbitrary student.
q_first = {"the": 0.7, "a": 0.3}
q_second = {"the": {"boat": 0.3, "ship": 0.7}, "a": {"ferry": 0.5, "boat": 0.5}}
full = -sum(p[a, b] * math.log(q_first[a] * q_second[a][b]) for a, b in p)
cross = lambda d, e: -sum(v * math.log(e[k]) for k, v in d.items())
grouped = cross(first, q_first) + sum(first[a] * cross(second[a], q_second[a]) for a in first)
assert math.isclose(full, grouped)

# A sampled string estimates the full objective without bias. The mode does not.
nll = {(a, b): -math.log(q_first[a] * q_second[a][b]) for a, b in p}
assert math.isclose(sum(p[s] * nll[s] for s in p), full)
assert not math.isclose(nll[beam(2)], full, rel_tol=.05)
# Exchanging sum and expectation relies on nonnegative terms.
assert all(-math.log(v) >= 0 for d in (q_first, *q_second.values()) for v in d.values())


def figure():
    body = '<path d="M28 130L130 70M28 130L130 190M130 70L250 40M130 70L250 100M130 190L250 160M130 190L250 220" stroke="#888" fill="none"/>'
    body += '<path d="M28 130L130 190L250 160" stroke="#2563b0" stroke-width="4" fill="none"/>'
    body += '<path d="M28 130L130 70L250 40" stroke="#c2620a" stroke-width="4" stroke-dasharray="7 4" fill="none"/>'
    for x, y in ((28, 130), (130, 70), (130, 190), (250, 40), (250, 100), (250, 160), (250, 220)):
        body += f'<circle cx="{x}" cy="{y}" r="4"/>'
    for x, y, text in ((48, 88, "the .6"), (48, 182, "a .4"), (160, 40, "boat .55"), (160, 108, "ship .45"),
                       (160, 160, "ferry .9"), (160, 224, "boat .1")):
        body += f'<text x="{x}" y="{y}">{text}</text>'
    for y, value in ((40, p["the", "boat"]), (100, p["the", "ship"]), (160, p["a", "ferry"]), (220, p["a", "boat"])):
        body += f'<text x="262" y="{y + 4}">{value:.2f}</text>'
    body += '<text x="8" y="20" fill="#c2620a">greedy, dashed</text><text x="8" y="254" fill="#2563b0">best string, solid</text>'
    body += '<text x="252" y="20">string prob.</text>'
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 264" font-family="sans-serif" font-size="13" '
            f'fill="#1a1a1a"><rect width="360" height="264" fill="#fff"/>{body}</svg>\n')


path = Path("public/figures/sequence-kd/tree.svg")
if "--figures" in sys.argv:
    path.write_text(figure())
assert path.read_text() == figure(), "rerun with --figures"
print("sequence-kd ok")
