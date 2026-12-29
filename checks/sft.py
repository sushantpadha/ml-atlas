import math
import torch
import torch.nn.functional as F

p = torch.tensor([0.9, 0.7, 0.2, 0.5, 0.25])      # targets: 2 prompt tokens, 2 answer tokens, stop
mask = torch.tensor([0., 0., 1., 1., 1.])
cost = -p.log()
print([round(c, 3) for c in cost.tolist()], (cost * mask).sum() / mask.sum(), cost.mean())
assert [round(c, 2) for c in cost.tolist()] == [0.11, 0.36, 1.61, 0.69, 1.39]
assert round(((cost * mask).sum() / mask.sum()).item(), 2) == 1.23 and round(cost.mean().item(), 2) == 0.83

# Masked targets give no gradient at their own position, and the prompt still matters.
torch.manual_seed(0)
layer = torch.nn.TransformerEncoderLayer(16, 2, 32, 0.0, batch_first=True, norm_first=True).eval()
embed, head = torch.nn.Embedding(11, 16), torch.nn.Linear(16, 11)
ids = torch.tensor([[3, 7, 2, 5, 9, 10]])
stop = ~torch.ones(5, 5, dtype=torch.bool).tril()
def scores(x):
    return head(layer(embed(x[:, :-1]), src_mask=stop))
s = scores(ids); s.retain_grad()
labels = ids[:, 1:].clone(); labels[0, :2] = -100
F.cross_entropy(s[0], labels[0]).backward()
assert s.grad[0, :2].abs().sum() == 0 and s.grad[0, 2:].abs().sum() > 0
assert embed.weight.grad[3].abs().sum() > 0            # first prompt token still learns
other = ids.clone(); other[0, 0] = 4
assert not torch.allclose(scores(other)[0, 2], s[0, 2].detach())

print("SFT and PPO share of GPT-3 compute", 4.9 / 3640, 60 / 3640)
assert round(4.9 / 3640 * 100, 2) == 0.13 and round(60 / 3640 * 100, 1) == 1.6
# Two demonstrations of one prompt: the best fit is their frequency.
theta = torch.zeros(3, requires_grad=True)
opt = torch.optim.SGD([theta], 1.0)
data = torch.tensor([0, 0, 0, 1])
for _ in range(3000):
    opt.zero_grad(); F.cross_entropy(theta.expand(4, 3), data).backward(); opt.step()
print(theta.softmax(0))
assert abs(theta.softmax(0)[0].item() - 0.75) < 0.01

# Three copies of answer "a stop" and one of "stop". Summing token costs gives P(a) = 0.75.
# Averaging within each conversation weights the two-token answer by one half, giving 0.6.
def best_first(weight_long, weight_short):
    return weight_long / (weight_long + weight_short)
assert best_first(3, 1) == 0.75 and best_first(3 / 2, 1) == 0.6
assert 11295 + 1430 == 12725
# The graded costs add to the negative log probability of the whole response.
assert math.isclose(-math.log(0.2 * 0.5 * 0.25), cost[2:].sum().item(), rel_tol=1e-6)
assert round(-math.log(0.025), 2) == 3.69
