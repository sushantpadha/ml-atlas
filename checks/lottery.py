from pathlib import Path

assert round(.8 ** 7, 4) == .2097
assert round(.8 ** 3, 3) == .512

# LeNet-300-100 without biases: 20% per round in hidden layers, 10% at the output.
hidden, output = 784 * 300 + 300 * 100, 100 * 10
assert hidden + output == 266_200 and round(.9 ** 7, 3) == .478
assert round((hidden * .8 ** 7 + output * .9 ** 7) / (hidden + output), 3) == .211

# Rounding: keep the integer count after each round.
count = 1000
for _ in range(7):
    count -= round(.2 * count)
assert count == 210


def box(x, y, w, text, fill="#f2f2f2"):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="34" rx="4" fill="{fill}" stroke="#1a1a1a"/>'
            f'<text x="{x + w / 2}" y="{y + 22}" text-anchor="middle">{text}</text>')


def arrow(x1, y1, x2, y2):
    return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="#1a1a1a" marker-end="url(#a)"/>'


body = ('<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
        '<path d="M0 0L10 5L0 10z"/></marker></defs>')
body += box(90, 10, 180, "initial weights w0") + arrow(180, 44, 180, 68)
body += box(60, 68, 240, "train, prune, reset, repeat") + arrow(180, 102, 180, 126)
body += box(115, 126, 130, "final mask m", "#fbe3d6")
body += arrow(150, 160, 95, 204) + arrow(210, 160, 265, 204)
body += box(15, 204, 160, "m times w0") + box(185, 204, 160, "m times new draw")
body += arrow(95, 238, 95, 262) + arrow(265, 238, 265, 262)
body += box(15, 262, 160, "train the same way") + box(185, 262, 160, "train the same way")
Path("public/figures/lottery/fork.svg").write_text(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 310" font-family="sans-serif" '
    f'font-size="13" fill="#1a1a1a"><rect width="360" height="310" fill="#fff"/>{body}</svg>\n'
)
