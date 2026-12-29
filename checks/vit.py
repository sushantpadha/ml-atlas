from math import ceil, exp, log, log1p

import torch
import torch.nn.functional as F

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
assert vit_size(768, 12, 32, 224, 1000) == 88_224_232
assert vit_size(1024, 24, 16, 224, 1000) == 304_326_632
assert vit_size(1280, 32, 14, 224, 1000) == 632_045_800
assert round(12 * 12 * 768**2 / 1e6, 1) == 84.9
assert vit_size(768, 12, 16, 224, 0) == 85_798_656

width, layers = 768, 12
costs = {}
for side, patch, rows, scores, billions in (
    (224, 32, 49, 2_500, 4.3),
    (224, 16, 196, 38_809, 17.4),
    (224, 8, 784, 616_225, 78.0),
    (384, 16, 576, 332_929, 55.1),
):
    assert (side // patch) ** 2 == rows
    tokens = rows + 1
    assert tokens**2 == scores
    quadratic = 2 * tokens**2 * width
    cost = layers * (12 * tokens * width**2 + quadratic)
    assert round(cost / 1e9, 1) == billions
    costs[side, patch] = cost
    if (side, patch) == (224, 16):
        assert round(100 * layers * quadratic / cost) == 4
assert 6 * width == 4608
assert round(costs[224, 8] / costs[224, 16], 1) == 4.5
assert round(616_225 / 38_809, 1) == 15.9

w = torch.tensor([2., 0., 0.]).softmax(0)
assert round(w[0].item(), 3) == 0.787
assert (384 // 16) ** 2 == 576 and round(577**2 / 197**2, 1) == 8.6
assert (224 // 32) ** 2 + 1 == 50 and round(197**2 / 50**2, 1) == 15.5

# Class output ignores patch order only when positions travel with the patches.
torch.manual_seed(0)
image = torch.randn(1, 3, 32, 48, dtype=torch.float64)
projection = torch.randn(16**2 * 3, 8, dtype=torch.float64)
flat_patches = F.unfold(image, 16, stride=16).transpose(1, 2)
assert flat_patches.shape == (1, 6, 768)
projected = flat_patches @ projection
assert projected.shape == (1, 6, 8)
torch.testing.assert_close(
    F.conv2d(image, projection.T.reshape(8, 3, 16, 16), stride=16)
    .flatten(2).transpose(1, 2),
    projected,
)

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

pixels = torch.randn(1, 9, 12)
projection = torch.randn(12, 16)
coordinates = torch.randperm(12)
transformed = pixels[:, order][:, :, coordinates] @ projection[coordinates]
positions = torch.cat([pos[:, :1], pos[:, 1:][:, order]], dim=1)
torch.testing.assert_close(
    net(torch.cat([cls, transformed], dim=1) + positions)[:, 0],
    read(pixels @ projection),
    atol=1e-5,
    rtol=1e-4,
)

# Resizing a position grid.
grid = torch.randn(1, 14 * 14, 8)
image = grid.reshape(1, 14, 14, 8).permute(0, 3, 1, 2)
big = torch.nn.functional.interpolate(image, size=(24, 24), mode="bicubic")
assert big.flatten(2).transpose(1, 2).shape == (1, 576, 8)

# Prediction prompt.
w = torch.tensor([2., 2., 0.]).softmax(0)
assert round(100 * w[0].item()) == 47 and round(100 * (w[0] + w[1]).item()) == 94


def grid(height, width):
    return torch.cartesian_prod(torch.arange(height), torch.arange(width))


pixels = torch.tensor(
    [[1, 2, 0, 1], [0, 3, 1, 2], [2, 1, 4, 0], [1, 0, 2, 3]],
    dtype=torch.float64,
)
sobel = torch.tensor([[1, 0, -1], [2, 0, -2], [1, 0, -1]], dtype=pixels.dtype)
expected = torch.tensor(
    [[-7, 1, 3, 1], [-9, -3, 4, 6], [-5, -6, 0, 11], [-1, -4, -5, 8]],
    dtype=pixels.dtype,
)
torch.testing.assert_close(F.conv2d(pixels[None, None], sobel[None, None], padding=1)[0, 0], expected)

offsets = grid(3, 3) - 1
keys = grid(6, 6)
queries = grid(4, 4) + 1
displacements = keys[None, :, :] - queries[:, None, :]
differences = displacements[None, :, :, :] - offsets[:, None, None, :]
squared_distances = differences.square().sum(dim=-1).to(pixels.dtype)
targets = squared_distances == 0
padded = F.pad(pixels, (1, 1, 1, 1)).flatten()
for alpha, error, places in ((2, 2.56, 2), (4, 0.438, 3), (8, 0.0084, 4)):
    attention = (-alpha * squared_distances).softmax(dim=-1)
    output = (sobel.flatten() @ (attention @ padded)).reshape(4, 4)
    max_error = (output - expected).abs().max().item()
    assert round(max_error, places) == error
    if alpha == 4:
        assert round(output[0, 0].item(), 2) == -6.72

    # Bound the tail beyond j = 8 using the minimum growth between successive squares.
    half_sum = sum(exp(-alpha * j**2) for j in range(1, 9))
    half_sum += exp(-alpha * 9**2) / (1 - exp(-alpha * 19))
    off_target_bound = -torch.expm1(torch.tensor(-2 * log1p(2 * half_sum), dtype=pixels.dtype))
    off_target_mass = attention.masked_fill(targets, 0).sum(dim=-1)
    assert off_target_mass.max() <= off_target_bound + 1e-14
    assert max_error <= 2 * padded.abs().max() * off_target_bound * sobel.abs().sum()

small = torch.tensor(-46., dtype=torch.float32).exp()
assert small > 0 and 1 + small == 1
assert torch.tensor(-104., dtype=torch.float32).exp() == 0

indicators = targets.to(pixels.dtype)
attention = (-2 * squared_distances).softmax(dim=-1)
assert torch.all(attention > 0)
query = 5
rows = attention[:, query]
missing = indicators[:, query] - (indicators[:, query] @ rows.pinverse()) @ rows
assert missing.norm() > 0.1

# Use a nonzero kernel sum so the uniform head contributes to the output.
kernel = sobel + 1
uniform = torch.full((padded.numel(),), 1 / padded.numel(), dtype=pixels.dtype)
attention = (log(2) * indicators).softmax(dim=-1)
torch.testing.assert_close((padded.numel() + 1) * attention - padded.numel() * uniform, indicators)
output = (padded.numel() + 1) * (kernel.flatten() @ (attention @ padded))
output -= padded.numel() * kernel.sum() * (uniform @ padded)
reference = F.conv2d(pixels[None, None], kernel[None, None], padding=1)
torch.testing.assert_close(output.reshape_as(reference), reference, atol=1e-12, rtol=0)


def patch_matrices(kernel, patch):
    out_channels, channels, side, _ = kernel.shape
    radius = side // 2
    sites = grid(patch, patch)
    matrices = []
    for offset in offsets:
        taps = offset * patch + sites[:, None, :] - sites[None, :, :] + radius
        valid = ((0 <= taps) & (taps < side)).all(dim=-1)
        y, x = taps.clamp(0, side - 1).unbind(dim=-1)
        weights = kernel[:, :, y, x] * valid
        matrices.append(weights.permute(2, 1, 3, 0).reshape(patch**2 * channels, patch**2 * out_channels))
    return torch.stack(matrices)


# Include r = P, a rectangular grid and an injective projection with spare position coordinates.
patch = 2
radius = patch
image = torch.randn(1, 3, 4, 6, dtype=torch.float64)
kernel = torch.randn(2, 3, 2 * radius + 1, 2 * radius + 1, dtype=image.dtype)
matrices = patch_matrices(kernel, patch)
content = 3 * patch**2
projection = torch.linalg.qr(torch.randn(content, content, dtype=image.dtype)).Q
image_patches = F.unfold(F.pad(image, (patch,) * 4), patch, stride=patch)[0]
image_patches = image_patches.reshape(3, patch**2, -1).permute(2, 1, 0).flatten(1)
ref = F.unfold(F.conv2d(image, kernel, padding=radius), patch, stride=patch)[0]
ref = ref.reshape(2, patch**2, -1).permute(2, 1, 0).flatten(1)

keys = grid(4, 5).to(image.dtype)
query_sites = grid(2, 3) + 1
query_indices = query_sites[:, 0] * 5 + query_sites[:, 1]
absolute_keys = torch.cat([keys, keys.square().sum(dim=1, keepdim=True)], dim=1)
tokens = torch.cat([image_patches @ projection, absolute_keys, torch.ones_like(keys[:, :1])], dim=1)
alpha = 40
output = torch.zeros_like(ref)
for offset, matrix in zip(offsets, matrices):
    query_map = torch.zeros(content + 4, 3, dtype=image.dtype)
    query_map[content, 0] = query_map[content + 1, 1] = 2 * alpha
    query_map[-1, :2] = 2 * alpha * offset
    query_map[-1, 2] = -alpha
    absolute_queries = tokens[query_indices] @ query_map
    attention = (absolute_queries @ tokens[:, content:content + 3].T).softmax(dim=1)
    centres = query_sites + offset
    relative_scores = -alpha * (keys[None, :, :] - centres[:, None, :]).square().sum(dim=2)
    torch.testing.assert_close(attention, relative_scores.softmax(dim=1))
    decoded_values = tokens[:, :content] @ (projection.T @ matrix)
    output += attention @ decoded_values
torch.testing.assert_close(output, ref, atol=1e-12, rtol=1e-12)

kernel = torch.randn(1, 3, 3, 3, dtype=torch.float64)
ranks = torch.linalg.matrix_rank(patch_matrices(kernel, 16)).tolist()
assert ranks == [1, 16, 1, 16, 256, 16, 1, 16, 1]
assert sum(ceil(rank / 64) for rank in ranks) == 12
