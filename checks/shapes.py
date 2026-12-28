import torch

x = torch.arange(18).reshape(3, 3, 2)
offset = torch.tensor([[10, 20], [30, 40], [50, 60]])
per_example = x + offset[:, None, :]
per_token = x + offset
print(per_example[1, 0], per_token[1, 0])
assert per_example.shape == per_token.shape
assert not torch.equal(per_example, per_token)

for b in range(3):
    for n in range(3):
        torch.testing.assert_close(per_example[b,n], x[b,n] + offset[b])
        torch.testing.assert_close(per_token[b,n], x[b,n] + offset[n])
expanded = offset[:,None,:].expand_as(x)
assert expanded.stride(1) == 0
assert expanded.data_ptr() == offset.data_ptr()
assert expanded.numel()==18 and offset.numel()==6
assert x.numel()*4==72
assert x.float().mean(1,keepdim=True).shape==(3,1,2)
assert x[:, :2].shape == (3,2,2)
try:
    x[:, :2] + offset
except RuntimeError:
    pass
else:
    raise AssertionError("Mismatched token axis should fail")
assert (x[:, :2] + offset[:,None,:]).shape==(3,2,2)
assert torch.broadcast_shapes((3,4,3,3),(3,1,1,3))==(3,4,3,3)
swap = torch.tensor([1, 0, 2])
good = x[swap] + offset[swap, None, :]
bad = x[swap] + offset[swap]
torch.testing.assert_close(good, per_example[swap])
assert not torch.equal(bad[2], per_token[2])
assert per_example.numel() * per_example.element_size() == 144
assert per_example.float().numel() * per_example.float().element_size() == 72
