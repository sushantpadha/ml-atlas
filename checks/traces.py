import sys
from pathlib import Path

# The worked example and its assumed token counts, including the rationale delimiter and final EOS.
assert 11 * 15 - 16 == 149 and 11 + 15 == 26
rationale, answer = 30, 2
supervised = {"answer": answer, "auxiliary": answer + rationale, "concatenated": rationale + answer}
decoded = {"answer": answer, "auxiliary": answer, "concatenated": rationale + answer}
assert supervised == {"answer": 2, "auxiliary": 32, "concatenated": 32}
assert decoded == {"answer": 2, "auxiliary": 2, "concatenated": 32}

# Table 2 of Hsieh et al.: finetuning, single task, multi-task.
table = {"e-SNLI": (88.38, 88.88, 89.51), "ANLI": (43.58, 43.50, 49.58),
         "CQA": (62.19, 61.37, 63.29), "SVAMP": (62.63, 63.00, 65.50)}
for name, (base, single, multi) in table.items():
    print(name, round(single - base, 2), round(multi - base, 2))
assert [round(m - b, 2) for b, s, m in table.values()] == [1.13, 6.0, 1.1, 2.87]
assert [k for k, (b, s, m) in table.items() if s < b] == ["ANLI", "CQA"]


def box(x, y, w, label, dashed=False):
    dash = ' stroke-dasharray="5 4"' if dashed else ""
    fill = "#fff" if dashed else "#dbe8f6"
    return (f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="4" fill="{fill}" stroke="#1a1a1a"{dash}/>'
            f'<text x="{x + w / 2}" y="{y + 20}" text-anchor="middle">{label}</text>')


def arrow(path):
    return f'<path d="{path}" stroke="#1a1a1a" fill="none" marker-end="url(#a)"/>'


def figure():
    body = ('<defs><marker id="a" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto">'
            '<path d="M0 0L8 4L0 8z"/></marker></defs>')
    body += '<text x="8" y="18">Auxiliary: two prompts</text>'
    body += box(8, 58, 110, "input x") + box(200, 32, 152, "answer y") + box(200, 88, 152, "rationale r", True)
    body += arrow("M118 68L198 48") + arrow("M118 78L198 102")
    body += '<text x="152" y="46" text-anchor="middle">[label]</text><text x="140" y="114" text-anchor="middle">[rationale]</text>'
    body += '<text x="8" y="156">Concatenated: one string</text>'
    body += box(8, 170, 80, "input x") + box(130, 170, 110, "rationale r") + box(272, 170, 80, "answer y")
    body += arrow("M88 185L128 185") + arrow("M240 185L270 185") + arrow("M48 200C48 236 312 236 312 202")
    body += '<text x="8" y="256">Filled: decoded at test time or given.</text>'
    body += '<text x="8" y="274">Dashed: used in training only.</text>'
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 284" font-family="sans-serif" font-size="13" '
            f'fill="#1a1a1a"><rect width="360" height="284" fill="#fff"/>{body}</svg>\n')


path = Path("public/figures/traces/graphs.svg")
if "--figures" in sys.argv:
    path.write_text(figure())
assert path.read_text() == figure(), "rerun with --figures"
print("traces ok")
