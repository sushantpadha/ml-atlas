import torch

images = torch.tensor([[1., 0.], [.8, .6], [0., 1.]])
texts = torch.tensor([[1., 0.], [.6, .8], [0., 1.]])
scores = images @ texts.T
print(scores)
print((2 * scores[0]).softmax(0))
print((2 * scores[:, 0]).softmax(0))

rotation = torch.tensor([[0., 1.], [-1., 0.]])
torch.testing.assert_close((images @ rotation) @ (texts @ rotation).T, scores)
for a in [images,texts]:
    torch.testing.assert_close(a.norm(dim=-1),torch.ones(3))
for middle in [[.6,.8],[.8,.6],[1.,0.]]:
    candidate=texts.clone()
    candidate[1]=torch.tensor(middle)
    s=images @ candidate.T
    print(s, (2*s).softmax(1), (2*s).softmax(0))
print("sharper", (4*scores[0]).softmax(0))
print("one tower rotated", images @ (texts @ rotation).T)
