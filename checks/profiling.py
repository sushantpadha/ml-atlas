import torch
from torch.profiler import profile, ProfilerActivity, record_function

model = torch.nn.Sequential(
    torch.nn.Linear(256, 1024), torch.nn.GELU(), torch.nn.Linear(1024, 256))
x = torch.randn(64, 256)
model(x)                                   # warm up first

activities = [ProfilerActivity.CPU]
if torch.cuda.is_available():
    model, x = model.cuda(), x.cuda()
    activities.append(ProfilerActivity.CUDA)
with profile(activities=activities, record_shapes=True) as trace:
    for _ in range(5):
        with record_function("forward"):
            model(x)
print(trace.key_averages().table(sort_by="self_cpu_time_total", row_limit=5))
# trace.export_chrome_trace("trace.json")  # open it in a trace viewer

calls = {e.key: e.count for e in trace.key_averages()}
assert calls["forward"] == 5 and calls["aten::linear"] == 10 and calls["aten::gelu"] == 5
from math import isclose
assert 100 - 8 / 2 == 96
def fit(n, t1, t2):
    return 2 * t1 - t2, (t2 - t1) / n
a, b = fit(32, 80, 88)
assert (a, b) == (72, .25) and a / 80 == .9 and a + b * 32 == 80 and a + b * 64 == 88
gain = lambda f, s: 1 / (1 - f + f / s)
assert round(gain(.08, 2), 2) == 1.04 and round(1 / .92, 2) == 1.09
assert isclose(100 / 96, gain(.08, 2))
assert 2 * 12 > 10
# overlapped CPU and GPU work: t = max(h, g n) breaks the two-point fit
over = lambda n: max(80, 1.5 * n)
assert (over(32), over(64)) == (80, 96) and fit(32, 80, 96) == (64, .5)
# y = 2x on a billion float32 values, A100 40 GB at 1555 GB/s
floor = 8e9 / 1555e9
assert round(floor * 1e3, 1) == 5.1 and round(floor / 6e-3 * 100) == 86
assert max(80, 1.5 * 32) == 80 and 2 * 12 == 24
print("ok")
