import sys
from pathlib import Path
import torch
import torch.nn.functional as F

torch.set_default_dtype(torch.float64)


def figure(name, height, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {height}" font-family="sans-serif" '
           f'font-size="13" fill="#1a1a1a"><rect width="360" height="{height}" fill="#fff"/>{body}</svg>\n')
    path = Path("public/figures/vlm") / name
    if "--figures" in sys.argv:
        path.write_text(svg)
    assert path.read_text() == svg, f"rerun with --figures: {path}"


assert (224 // 14) ** 2 == 256 and 1024 * 4096 == 4_194_304

# A toy causal decoder: one attention layer and an output head.
torch.manual_seed(0)
N, d_v, d, V, q_len, a_len = 3, 5, 4, 7, 2, 2
Z = torch.randn(N, d_v)
W = torch.randn(d_v, d, requires_grad=True)
E = torch.randn(V, d)
head = torch.randn(d, V, requires_grad=True)
ids = torch.tensor([1, 2, 3, 4])  # two prompt tokens, two answer tokens
L = N + q_len + a_len


def loss_fn():
    H = torch.cat([Z @ W, E[ids]])
    mask = torch.ones(L, L, dtype=torch.bool).tril()
    scores = (H @ H.T).masked_fill(~mask, float("-inf"))
    out = scores.softmax(1) @ H
    logits = out @ head
    answer = range(N + q_len, L)
    return -sum(logits[i - 1].log_softmax(0)[ids[i - N]] for i in answer)


H = torch.cat([Z @ W, E[ids]]).detach().requires_grad_()
loss_fn().backward()
g_W, g_head = W.grad.clone(), head.grad.clone()
assert g_W.abs().sum() > 0  # the frozen head still passes gradient to W
# Stage 1: freeze the decoder, the connector gradient is Z^T dL/dH_img.
H_img = (Z @ W).detach().requires_grad_()
Ht = torch.cat([H_img, E[ids]])
mask = torch.ones(L, L, dtype=torch.bool).tril()
out = (Ht @ Ht.T).masked_fill(~mask, float("-inf")).softmax(1) @ Ht
logits = out @ head.detach()
(-sum(logits[i - 1].log_softmax(0)[ids[i - N]] for i in range(N + q_len, L))).backward()
torch.testing.assert_close(g_W, Z.T @ H_img.grad)

exec('''
import torch
import torch.nn.functional as F

N, d_v, d, vocab = 3, 5, 4, 7
Z = torch.randn(N, d_v)                        # patch features from the vision tower
W = torch.nn.Linear(d_v, d, bias=False)        # the trainable connector
E = torch.nn.Embedding(vocab, d)
ids = torch.tensor([1, 2, 3, 4])               # q1 q2 a1 a2
inputs = torch.cat([W(Z), E(ids)])             # [N + 4, d], image vectors first
logits = torch.randn(len(inputs), vocab)       # stand-in for the causal decoder's output
labels = torch.full((len(inputs),), -100)
labels[N + 2:] = ids[2:]                       # only answer positions are labelled
loss = F.cross_entropy(logits[:-1], labels[1:], reduction="sum", ignore_index=-100)
print(inputs.shape, loss)
''', {})


names = ["v1", "v2", "q1", "q2", "a1", "a2"]
body = '<text x="8" y="16">Attention: row may read the blue columns</text>'
for i, n in enumerate(names):
    body += f'<text x="{90 + 36 * i}" y="40" text-anchor="middle">{n}</text>'
    body += f'<text x="62" y="{66 + 30 * i}" text-anchor="end">{n}</text>'
    for j in range(6):
        fill = "#2563b0" if j <= i else "#fff"
        body += f'<rect x="{72 + 36 * j}" y="{48 + 30 * i}" width="36" height="30" fill="{fill}" stroke="#999"/>'
body += '<text x="8" y="258">Loss: output position scores next token</text>'
for i, n in enumerate(names):
    target = {3: "a1", 4: "a2"}.get(i)
    fill = "#c2620a" if target else "#eee"
    body += f'<rect x="{12 + 56 * i}" y="270" width="52" height="30" fill="{fill}"/>'
    body += f'<text x="{38 + 56 * i}" y="290" text-anchor="middle" fill="{"#fff" if target else "#1a1a1a"}">{n}</text>'
    body += f'<text x="{38 + 56 * i}" y="318" text-anchor="middle">{"→" + target if target else "none"}</text>'
body += '<text x="8" y="342" fill="#555">v1, v2 are image patches. q is the prompt.</text>'
figure("masks.svg", 352, body)
torch.set_default_dtype(torch.float32)  # later scripts share this process
# The drop in optimal loss from seeing v is I(a; v | q), here on a random joint p(a, v, q).
p = torch.rand(3, 4, 2)
p /= p.sum()
pq, pvq, paq = p.sum((0, 1)), p.sum(0), p.sum(1)
h_q = -(paq * (paq / pq).log()).sum()
h_vq = -(p * (p / pvq).log()).sum()
info = (p * (p * pq / (paq[:, None] * pvq)).log()).sum()
torch.testing.assert_close(h_q - h_vq, info)
torch.testing.assert_close((Z @ W)[1], sum(Z[1, j] * W[j] for j in range(d_v)))
print("vlm ok")
