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

print("fitnets ok")
