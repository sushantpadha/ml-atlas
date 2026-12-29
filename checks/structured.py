import math
from pathlib import Path

import torch
import torch.nn.functional as F

torch.manual_seed(0)
torch.set_default_dtype(torch.float64)


def ffn(x, w1, b1, w2, b2):
    return torch.relu(x @ w1 + b1) @ w2 + b2


def attention(x, q, k, v, o, heads, xi=None, biases=(0, 0, 0, 0)):
    n, d_h = x.shape[0], q.shape[1] // heads
    b_q, b_k, b_v, b_o = biases
    queries, keys, values = [
        (x @ weight + bias).reshape(n, heads, d_h).transpose(0, 1)
        for weight, bias in ((q, b_q), (k, b_k), (v, b_v))
    ]
    out = torch.softmax(queries @ keys.transpose(1, 2) / math.sqrt(d_h), -1) @ values
    if xi is not None:
        out = out * xi[:, None, None]
    return out.transpose(0, 1).reshape(n, heads * d_h) @ o + b_o


n, d, f = 5, 8, 12
x = torch.randn(n, d)
w1, b1, w2, b2 = torch.randn(d, f), torch.randn(f), torch.randn(f, d), torch.randn(d)
j = 3
keep = [i for i in range(f) if i != j]
gate = torch.ones(f)
gate[j] = 0
masked = (torch.relu(x @ w1 + b1) * gate) @ w2 + b2
compact = ffn(x, w1[:, keep], b1[keep], w2[keep], b2)
torch.testing.assert_close(masked, compact)
size = lambda *a: sum(t.numel() for t in a)
assert size(w1, b1, w2, b2) - size(w1[:, keep], b1[keep], w2[keep], b2) == 2 * d + 1

heads, d_h, m = 4, 2, 1
q, k, v, o = (torch.randn(d, d) for _ in range(4))
cols = [i for i in range(d) if not m * d_h <= i < (m + 1) * d_h]
xi = torch.ones(heads)
xi[m] = 0
small = attention(x, q[:, cols], k[:, cols], v[:, cols], o[cols], heads - 1)
torch.testing.assert_close(attention(x, q, k, v, o, heads, xi), small)
assert size(q, k, v, o) - size(q[:, cols], k[:, cols], v[:, cols], o[cols]) == 4 * d * d_h

assert 4 * 512 * 64 == 131072 and 131072 / (4 * 512 ** 2) == .125
assert 2 * 512 + 1 == 1025


# Gate derivatives from one backward pass, against finite differences.
gates = torch.ones(heads, requires_grad=True)
score = lambda g: (attention(x, q, k, v, o, heads, g) ** 2).mean()
grad, = torch.autograd.grad(score(gates), gates)
for i in range(heads):
    step = torch.zeros(heads)
    step[i] = 1e-6
    ones = torch.ones(heads)
    torch.testing.assert_close(grad[i], (score(ones + step) - score(ones - step)) / 2e-6, rtol=1e-5, atol=1e-8)
# Table 4 of Michel et al., examples per second before and after cutting half the heads.
for before, after, gain in ((17., 17.3, 1.9), (67.3, 69.1, 2.7), (114., 134., 17.5), (124.7, 146.6, 17.5)):
    assert abs(100 * (after / before - 1) - gain) < .2


def check_compaction():
    # Equation (2) uses the gate after a nonhomogeneous activation.
    channels = torch.linspace(0.2, 0.9, f)
    channels[j] = 0
    small_w2 = channels[keep, None] * w2[keep]
    masked = (torch.sigmoid(x @ w1 + b1) * channels) @ w2 + b2
    compact = torch.sigmoid(x @ w1[:, keep] + b1[keep]) @ small_w2 + b2
    torch.testing.assert_close(masked, compact, rtol=1e-12, atol=1e-12)

    # Equation (3) keeps the output bias and slices all three incoming biases.
    head_gates = torch.tensor([0.7, 0, 0.4, 1])
    scales = head_gates.repeat_interleave(d_h)[cols, None]
    b_q, b_k, b_v, b_o = (torch.randn(d) for _ in range(4))
    biases = (b_q, b_k, b_v, b_o)
    small_biases = (b_q[cols], b_k[cols], b_v[cols], b_o)
    masked = attention(x, q, k, v, o, heads, head_gates, biases)
    compact = attention(x, q[:, cols], k[:, cols], v[:, cols], scales * o[cols],
                        heads - 1, biases=small_biases)
    torch.testing.assert_close(masked, compact, rtol=1e-12, atol=1e-12)
    assert size(*biases) - size(*small_biases) == 3 * d_h

    # Equation (4) and the two sublayers with a shared residual support.
    # The fractional case folds each residual writer's scale into its weights and bias.
    for residual in (torch.tensor([1., 0, 1, 1, 0, 1, 0, 1]),
                     torch.tensor([0.4, 0, 0.7, 1, 0, 0.6, 0, 0.9])):
        retained = residual != 0
        width = int(retained.sum())
        writer_scale = residual[retained]
        masked_x = x * residual
        compact_x = x[:, retained] * writer_scale

        def normalise(masked_stream, compact_stream):
            gamma, beta = torch.randn(d), torch.randn(d)
            eps = 1e-5
            active = masked_stream[:, retained]
            centered = active - active.mean(dim=-1, keepdim=True)
            var = centered.square().mean(dim=-1, keepdim=True)
            scattered = torch.zeros_like(masked_stream)
            scattered[:, retained] = gamma[retained] * centered / (var + eps).sqrt() + beta[retained]
            compact_norm = F.layer_norm(compact_stream, (width,), gamma[retained], beta[retained], eps)
            torch.testing.assert_close(scattered[:, retained], compact_norm, rtol=1e-12, atol=1e-12)
            return scattered, compact_norm

        for _ in range(2):
            masked_norm, compact_norm = normalise(masked_x, compact_x)
            masked_x = masked_x + attention(masked_norm, q, k, v, o, heads, head_gates, biases) * residual
            compact_x = compact_x + attention(
                compact_norm, q[retained][:, cols], k[retained][:, cols], v[retained][:, cols],
                scales * o[cols][:, retained] * writer_scale,
                heads - 1, biases=(*small_biases[:3], b_o[retained] * writer_scale),
            )
            masked_norm, compact_norm = normalise(masked_x, compact_x)
            masked_x = masked_x + ((torch.sigmoid(masked_norm @ w1 + b1) * channels) @ w2 + b2) * residual
            compact_x = compact_x + (
                torch.sigmoid(compact_norm @ w1[retained][:, keep] + b1[keep])
                @ (small_w2[:, retained] * writer_scale) + b2[retained] * writer_scale
            )
            torch.testing.assert_close(masked_x[:, retained], compact_x, rtol=1e-12, atol=1e-12)

        masked_norm, compact_norm = normalise(masked_x, compact_x)
        projection = torch.randn(d, 3)
        expected_projection = masked_norm @ projection
        torch.testing.assert_close(
            expected_projection, compact_norm @ projection[retained], rtol=1e-12, atol=1e-12,
        )
        release_projection = compact_norm @ (projection * residual[:, None])[retained]
        if torch.all(writer_scale == 1):
            torch.testing.assert_close(expected_projection, release_projection, rtol=1e-12, atol=1e-12)
        else:
            assert float((expected_projection - release_projection).abs().max()) > 0.01

    padded = torch.tensor([1., 3., 0.])
    assert padded[:2].mean().item() == 2 and padded[:2].var(correction=0).item() == 1
    assert math.isclose(padded.mean().item(), 4 / 3)
    assert math.isclose(padded.var(correction=0).item(), 14 / 9)
    assert not torch.allclose(F.layer_norm(padded, (3,))[:2], F.layer_norm(padded[:2], (2,)))


check_compaction()


def block_weights(width, head_count, channels, head_width=64):
    return width * (4 * head_width * head_count + 2 * channels)


# Equation (1), including the overlap between the two structural cuts.
original = block_weights(512, 8, 2048)
head_cut = original - block_weights(512, 7, 2048)
residual_cut = original - block_weights(448, 8, 2048)
combined_cut = original - block_weights(448, 7, 2048)
assert (original, head_cut, residual_cut, combined_cut) == (3145728, 131072, 393216, 507904)
assert head_cut + residual_cut - combined_cut == 4 * 64 * 64 == 16384
assert round(77 * 2 * 512 * 2048 / 1e6) == 161
assert round(77 * 4 * 512 * 8 * 64 / 1e6) == 81
assert round(2 * 77**2 * 8 * 64 / 1e6) == 6

# Equations (6)-(7). Evaluate the gate on a uniform midpoint grid.
a, temperature, left, right = 0., 2 / 3, -0.1, 1.1
open_prob = torch.sigmoid(torch.tensor(a - temperature * math.log(-left / right)))
one_prob = torch.sigmoid(torch.tensor(a - temperature * math.log((1 - left) / (right - 1))))
u = (torch.arange(10_000) + 0.5) / 10_000
z = (torch.sigmoid((u.logit() + a) / temperature) * (right - left) + left).clamp(0, 1)
assert round(open_prob.item(), 3) == .832 and round(one_prob.item(), 3) == .168
assert abs((z > 0).double().mean() - open_prob) < 1e-4
assert abs((z == 1).double().mean() - one_prob) < 1e-4
assert math.isclose(z.mean().item(), .5, abs_tol=1e-12)
clamp_upper = math.log(100)
clamp_probs = torch.sigmoid(torch.tensor([-clamp_upper, clamp_upper]) - temperature * math.log(-left / right))
assert tuple(round(prob.item(), 3) for prob in clamp_probs) == (.047, .998)
assert round(torch.sigmoid(torch.tensor(0.8 * clamp_upper / temperature)).item(), 3) == .996

# Equation (8) uses survival probabilities for two distinct gates per weight.
expected = block_weights(512 * .5, 8 * .5, 2048 * .5)
assert expected == 786432 == original / 4
expected_heads = 12 * .775
retained_heads = 12 - round(12 - expected_heads)
assert (round(expected_heads, 1), retained_heads) == (9.3, 9)
assert (round(12 * expected_heads, 1), 12 * retained_heads) == (111.6, 108)

# Supplement Table 9 uses mean head and channel counts across 12 blocks.
image_before = 12 * block_weights(768, 12, 3072)
image_after = 12 * block_weights(537, 9.3, 2044.7)
text_before = 12 * block_weights(512, 8, 2048)
text_after = 12 * block_weights(508, 5, 749.4)
assert [round(count / 1e6, 1) for count in (image_before, image_after, text_before, text_after)] == [
    84.9, 41.7, 37.7, 16.9,
]
assert round(100 * (image_after + text_after) / (image_before + text_before), 1) == 47.8

# TinyCLIP Table 1 gives the throughput and MACs for these inference configurations.
for throughput, ratio in ((3191, 1.30), (4641, 1.89), (2905, 1.18), (3682, 1.50), (5504, 2.24)):
    assert round(throughput / 2452, 2) == ratio
assert 7.4 / 3.7 == 2 and round(7.4 / 1.9, 2) == 3.89
assert math.isclose(65.7 - 53.7, 12)

# Worked channel example and the curvature examples in the appendix.
activation = torch.relu(
    torch.tensor([1., 2.]) @ torch.tensor([[1., 0., -1.], [0., 1., 1.]]) + torch.tensor([0., -1., 0.])
)
output = torch.tensor([[1., 0.], [2., 1.], [0., 3.]])
torch.testing.assert_close(activation @ output, torch.tensor([3., 4.]))
torch.testing.assert_close((activation * torch.tensor([1., 0., 1.])) @ output, torch.tensor([1., 3.]))
weights, diagonal = torch.tensor([.1, 1.]), torch.tensor([100., .1])
torch.testing.assert_close(.5 * diagonal * weights.square(), torch.tensor([.5, .05]))
delta = -torch.ones(2)
for cross, cost in ((-.9, .1), (.9, 1.9)):
    hessian = torch.tensor([[1., cross], [cross, 1.]])
    assert math.isclose((.5 * delta @ hessian @ delta).item(), cost)


def block(x0, y0, wide, tall, cut, vertical, name, dims):
    s = f'<rect x="{x0}" y="{y0}" width="{wide}" height="{tall}" fill="#e8e8e8" stroke="#1a1a1a"/>'
    if vertical:
        s += f'<rect x="{x0 + cut}" y="{y0}" width="14" height="{tall}" fill="#c0562b"/>'
    else:
        s += f'<rect x="{x0}" y="{y0 + cut}" width="{wide}" height="14" fill="#c0562b"/>'
    s += f'<text x="{x0 + wide / 2}" y="{y0 - 8}" text-anchor="middle">{name}</text>'
    s += f'<text x="{x0 + wide / 2}" y="{y0 + tall + 18}" text-anchor="middle">{dims}</text>'
    return s


body = "".join(block(15 + 118 * i, 28, 96, 96, 34, True, name, "512 x 448")
               for i, name in enumerate(("W_Q", "W_K", "W_V")))
body += block(132, 184, 96, 96, 34, False, "W_O", "448 x 512")
body += '<text x="180" y="326" text-anchor="middle">Orange: the 64 columns or rows of one head</text>'
Path("public/figures/structured/cuts.svg").write_text(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 336" font-family="sans-serif" '
    f'font-size="13" fill="#1a1a1a"><rect width="360" height="336" fill="#fff"/>{body}</svg>\n'
)

import torch

d, h, d_h, m = 8, 4, 2, 1
x = torch.randn(5, d)
w_q = torch.randn(d, h * d_h)
keep = torch.ones(h * d_h, dtype=torch.bool)
keep[m * d_h:(m + 1) * d_h] = False
assert (x @ w_q[:, keep]).shape == (5, (h - 1) * d_h)
torch.testing.assert_close(x @ w_q[:, keep], (x @ w_q)[:, keep])
