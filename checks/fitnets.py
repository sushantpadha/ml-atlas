import sys
from pathlib import Path
import torch

d = torch.double
S = torch.tensor([[1., 2.], [0., 1.]], dtype=d, requires_grad=True)  # [n, s]
A = torch.tensor([[1., 0., 1.], [0., 1., 0.]], dtype=d, requires_grad=True)  # [s, t]
Hint = torch.tensor([[0., 2., 1.], [1., 1., 1.]], dtype=d)  # [n, t]
loss = 0.5 * (S @ A - Hint).pow(2).sum()
loss.backward()
with torch.no_grad():
    R = S @ A - Hint
    print(loss.item(), R.tolist(), S.grad.tolist(), A.grad.tolist())
    assert loss.item() == 1.5
    torch.testing.assert_close(R, torch.tensor([[1., 0., 0.], [-1., 0., -1.]], dtype=d))
    torch.testing.assert_close(S.grad, R @ A.T)
    torch.testing.assert_close(S.grad, torch.tensor([[1., 0.], [-2., 0.]], dtype=d))
    torch.testing.assert_close(A.grad, S.T @ R)
    torch.testing.assert_close(A.grad, torch.tensor([[1., 0., 0.], [1., 0., -1.]], dtype=d))
    step = 0.1
    after = 0.5 * ((S - step * S.grad) @ (A - step * A.grad) - Hint).pow(2).sum()
    assert after < loss

# Convolutional regressor: N_g - k + 1 = N_h
Ng, Nh, Og, Oh = 10, 8, 32, 128
k = Ng - Nh + 1
conv = torch.nn.Conv2d(Og, Oh, k, bias=False)
assert conv(torch.zeros(1, Og, Ng, Ng)).shape == (1, Oh, Nh, Nh)
conv_params = conv.weight.numel()
dense_params = Ng * Ng * Og * Nh * Nh * Oh
print(k, conv_params, dense_params, dense_params / conv_params)
assert (k, conv_params, dense_params) == (3, 36864, 26214400)

def figure(name, height, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {height}" font-family="sans-serif" '
           f'font-size="13" fill="#1a1a1a"><rect width="360" height="{height}" fill="#fff"/>{body}</svg>\n')
    path = Path("public/figures/fitnets") / name
    if "--figures" in sys.argv:
        path.write_text(svg)
    assert path.read_text() == svg, f"rerun with --figures: {path}"


def text(x, y, s, anchor="middle", colour="#1a1a1a", size=13):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{colour}" font-size="{size}">{s}</text>'


def box(x, y, w, label, fill, dash=False):
    extra = ' stroke-dasharray="5 3"' if dash else ""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="34" rx="4" fill="{fill}" stroke="#555"{extra}/>'
            + text(x + w / 2, y + 22, label))


def arrow(path, x, y, down=False):
    head = f"M{x - 4} {y - 8}h8l-4 8z" if down else f"M{x - 8} {y - 4}v8l8 -4z"
    return f'<path d="{path}" fill="none" stroke="#333" stroke-width="1.5"/><path d="{head}" fill="#333"/>'


T_FILL, S_FILL, OFF = "#e8e8e8", "#dbe8f8", "#fff"
body = text(8, 18, "Pass 1: hint", "start", size=14)
body += box(10, 30, 130, "teacher to h", T_FILL) + arrow("M140 47H290V76", 290, 76, True) + text(184, 40, "H", size=12)
body += box(10, 90, 90, "student to g", S_FILL) + arrow("M100 107H130", 130, 107) + text(114, 100, "S", size=12)
body += box(130, 90, 70, "adapter", S_FILL, True) + arrow("M200 107H230", 230, 107) + text(214, 100, "SA", size=12)
body += box(230, 76, 120, "hint loss", OFF)
body += box(130, 140, 140, "rest of student", OFF, True) + text(280, 162, "not run", "start", size=12)
body += text(8, 200, "Pass 2: whole student", "start", size=14)
body += box(10, 212, 130, "teacher, all", T_FILL) + arrow("M140 229H290V256", 290, 256, True)
body += box(10, 270, 90, "student to g", S_FILL) + arrow("M100 287H120", 120, 287) + box(120, 270, 100, "rest of it", S_FILL)
body += arrow("M220 287H230", 230, 287) + box(230, 256, 120, "task + KD loss", OFF)
body += text(180, 326, "blue is trained; dashed adapter is discarded", size=12)
figure("two-passes.svg", 336, body)
print("fitnets ok")
