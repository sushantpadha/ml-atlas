import torch
from torch.nn.functional import scaled_dot_product_attention as attend

torch.manual_seed(0)
x = torch.randn(1, 4, 8)
causal = torch.ones(4, 4, dtype=torch.bool).tril()
before = attend(x, x, x, attn_mask=causal)
x2 = x.clone()
x2[0, 3] += 5.0
after = attend(x2, x2, x2, attn_mask=causal)
print((before - after).abs().amax(-1))

moved = (before - after).abs().amax(-1)[0]
assert (moved[:3] == 0).all() and moved[3] > 0

r = lambda t: [round(v, 3) for v in t.tolist()]
for future, late in [(0., [0.665, 0.245, 0.0]), (5., [0.047, 0.017, 0.0])]:
    s = torch.tensor([2., 1., future])
    hide = torch.tensor([1., 1., 0.])
    zero_score = (s * hide).softmax(0)
    zero_weight = s.softmax(0) * hide
    minus_inf = s.masked_fill(hide == 0, -torch.inf).softmax(0)
    print(future, r(zero_score), r(zero_weight), r(minus_inf), round(zero_weight.sum().item(), 3))
    assert r(zero_score) == [0.665, 0.245, 0.09]
    assert r(zero_weight) == late
    assert r(minus_inf) == [0.731, 0.269, 0.0]
    torch.testing.assert_close(minus_inf[:2], s[:2].softmax(0))
    torch.testing.assert_close(zero_weight / zero_weight.sum(), minus_inf)
    assert round(zero_weight.sum().item(), 2) == (0.91 if future == 0 else 0.06)

# Masked scores get no gradient.
s = torch.tensor([2., 1., 5.], requires_grad=True)
s.masked_fill(torch.tensor([False, False, True]), -torch.inf).softmax(0)[0].backward()
assert s.grad[2] == 0 and s.grad[0] > 0

# Combined mask for "the ferry left <pad>".
real = torch.tensor([[True, True, True, False]])
allowed = causal & real[:, None, None]
assert allowed.shape == (1, 1, 4, 4)
assert allowed[0, 0].int().tolist() == [[1,0,0,0],[1,1,0,0],[1,1,1,0],[1,1,1,0]]
n = 1024
assert n * (n + 1) // 2 == 524_800 and n * n == 1_048_576

# The two PyTorch entry points use opposite booleans.
layer = torch.nn.MultiheadAttention(8, 1, bias=False, batch_first=True)
_, w = layer(x, x, x, attn_mask=~causal)
assert (w[0].triu(1) == 0).all()
_, w = layer(x, x, x, attn_mask=causal & ~torch.eye(4, dtype=torch.bool))
assert (w[0].tril(-1) == 0).all() and w[0, 0, 3] > 0

# Left padding under a causal mask leaves an empty row.
left = causal & torch.tensor([False, True, True, True])
assert not left[0].any()
assert torch.full((4,), -torch.inf).softmax(0).isnan().all()
assert (attend(x, x, x, attn_mask=left)[0, 0] == 0).all()
assert torch.tensor(-1e9).half() == -torch.inf

# Prediction prompt.
w = torch.tensor([0., 0., -5.]).softmax(0)
assert round(100 * w[2].item(), 1) == 0.3 and round(w[0].item(), 3) == 0.498

# Two documents of 3 and 5 tokens packed into one sequence.
doc = torch.tensor([0] * 3 + [1] * 5)
packed = torch.ones(8, 8, dtype=torch.bool).tril() & (doc[:, None] == doc[None])
assert packed.sum() == 21 and torch.ones(8, 8).tril().sum() == 36
