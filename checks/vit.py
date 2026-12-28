import torch

def vit_size(d, layers, patch, side, classes, channels=3):
    tokens = (side // patch) ** 2 + 1
    embed = (channels * patch**2 + 1) * d + d + tokens * d
    attention = 4 * d * d + 4 * d
    mlp = 8 * d * d + 5 * d
    norms = 4 * d
    head = 2 * d + (d + 1) * classes
    return embed + layers * (attention + mlp + norms) + head

print(vit_size(768, 12, 16, 224, 1000))
print(vit_size(768, 12, 32, 224, 1000))

assert vit_size(768, 12, 16, 224, 1000) == 86_567_656
assert round(12 * 12 * 768**2 / 1e6, 1) == 84.9
# The three Table 1 sizes, without a head, in millions: 86, 307 and 632.
bare = lambda d, layers, patch: vit_size(d, layers, patch, 224, 0) / 1e6
print("without a head", bare(768, 12, 16), bare(1024, 24, 16), bare(1280, 32, 14))
assert round(bare(768, 12, 16)) == 86

w = torch.tensor([2., 0., 0.]).softmax(0)
assert round(100 * w[0].item()) == 79
assert (384 // 16) ** 2 == 576 and round(577**2 / 197**2, 1) == 8.6
assert (224 // 32) ** 2 + 1 == 50 and round(197**2 / 50**2, 1) == 15.5

# Class output ignores patch order only when positions travel with the patches.
torch.manual_seed(0)
layer = torch.nn.TransformerEncoderLayer(16, 2, 64, 0.0, batch_first=True, norm_first=True)
net = torch.nn.TransformerEncoder(layer, 2, enable_nested_tensor=False).eval()
patches, pos, cls = torch.randn(1, 9, 16), torch.randn(1, 10, 16), torch.randn(1, 1, 16)
order = torch.randperm(9)
def read(p, shuffle_after=False, use_pos=True):
    x = torch.cat([cls, p], 1) + (pos if use_pos else 0)
    if shuffle_after:
        x = torch.cat([x[:, :1], x[:, 1:][:, order]], 1)
    return net(x)[:, 0]
base = read(patches)
torch.testing.assert_close(read(patches, shuffle_after=True), base, atol=1e-5, rtol=1e-4)
assert (read(patches[:, order]) - base).abs().max() > 1e-3
torch.testing.assert_close(read(patches[:, order], use_pos=False), read(patches, use_pos=False), atol=1e-5, rtol=1e-4)

# Resizing a position grid.
grid = torch.randn(1, 14 * 14, 8)
image = grid.reshape(1, 14, 14, 8).permute(0, 3, 1, 2)
big = torch.nn.functional.interpolate(image, size=(24, 24), mode="bicubic")
assert big.flatten(2).transpose(1, 2).shape == (1, 576, 8)

# Prediction prompt.
w = torch.tensor([2., 2., 0.]).softmax(0)
assert round(100 * w[0].item()) == 47 and round(100 * (w[0] + w[1]).item()) == 94
