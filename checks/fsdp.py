import torch
from torch.distributed.fsdp import MixedPrecisionPolicy, fully_shard


def shard_by_layer(model, mesh=None):  # mesh=None means all ranks
    policy = MixedPrecisionPolicy(param_dtype=torch.bfloat16)  # gather in bf16
    for block in model.blocks:
        fully_shard(block, mesh=mesh, mp_policy=policy)
    fully_shard(model, mesh=mesh, mp_policy=policy)  # embeddings, norm, head
    return torch.optim.AdamW(model.parameters())  # create after sharding

from math import isclose
import os, subprocess, sys, tempfile

P, L, N, C, W = 7e9, 32, 8, 989.5e12, 450e9
layer = P / L
assert 16 * P / N == 14e9 and 16 * P == 112e9
assert round(2 * layer / 1e9, 2) == .44 and round(3 * 2 * layer / 1e9, 1) == 1.3
assert 2 * P == 14e9
gather = 2 * layer * (N - 1) / N / W
comp = lambda n: 2 * layer * n / C
assert round(gather * 1e3, 2) == .85 and round(comp(4096) * 1e3, 1) == 1.8 and round(comp(1024) * 1e3, 2) == .45

def forward(layers, n, early):
    link = gpu = 0
    for i in range(layers):
        ask = gpu if not early or i == 0 else started
        link = max(link, ask) + gather
        started = max(gpu, link)
        gpu = started + comp(n)
    return gpu
assert round(forward(4, 4096, False) * 1e3, 1) == 10.6 and round(forward(4, 4096, True) * 1e3, 1) == 8.1
wait = lambda n, early: (forward(L, n, early) - L * comp(n)) * 1e3
assert round(wait(4096, False)) == 27 and round(wait(4096, True), 2) == .85
assert wait(1024, True) > 10
assert round(C / W, -2) == 2200 and round(C / 400e9, -2) == 2500
assert round(173 / 312, 2) == .55 and round(186 / 312, 2) == .60
assert 16 * P / 2 == 56e9 and 22 < 80 - 56 - 1.3 < 23

# one sharded step on four simulated GPUs, one layer unsharded at a time
torch.manual_seed(0)
N, D = 4, 8
shapes = [(D, D)] * 3
full = [torch.randn(s).double() / 3 for s in shapes]
xs = [torch.randn(5, D).double() for _ in range(N)]
ref = [w.clone().requires_grad_() for w in full]
def net(ws, x):
    for w in ws:
        x = torch.tanh(x @ w)
    return (x**2).mean()
(sum(net(ref, x) for x in xs) / N).backward()

shards = [list(w.flatten().chunk(N)) for w in full]    # shards[layer][gpu]
live = peak = 0
def take(i):
    global live, peak
    live += 1; peak = max(peak, live)
    return torch.cat(shards[i]).view(shapes[i])
def drop():
    global live
    live -= 1
acts = [[x] for x in xs]
for i in range(3):
    w = take(i)
    for a in acts:
        a.append(torch.tanh(a[-1] @ w))
    drop()
back = [2 * a[-1] / a[-1].numel() for a in acts]
for i in reversed(range(3)):
    w, local = take(i), []
    for r in range(N):
        d = back[r] * (1 - acts[r][i + 1]**2)
        local.append((acts[r][i].T @ d).flatten())
        back[r] = d @ w.T
    drop()
    mine = [sum(g.chunk(N)[r] for g in local) / N for r in range(N)]    # reduce-scatter
    torch.testing.assert_close(torch.cat(mine).view(shapes[i]), ref[i].grad)
    shards[i] = [s - .1 * g for s, g in zip(shards[i], mine)]
assert peak == 1
for s, w, r in zip(shards, full, ref):
    torch.testing.assert_close(torch.cat(s).view(D, D), w - .1 * r.grad)


# the sample on two CPU processes with gloo, counting the collectives of one step
def worker(rank, store, mode):
    import torch.distributed as dist
    from torch import nn
    from torch.distributed.device_mesh import init_device_mesh
    from torch.utils.checkpoint import checkpoint

    dist.init_process_group("gloo", init_method=f"file://{store}", rank=rank, world_size=2)

    class Model(nn.Module):
        def __init__(self):
            super().__init__()
            self.blocks = nn.ModuleList(nn.Linear(8, 8) for _ in range(3))
            self.head = nn.Linear(8, 2)

        def forward(self, x):
            for block in self.blocks:
                if mode == "checkpoint":
                    x = checkpoint(block, x, use_reentrant=False).relu()
                else:
                    x = block(x).relu()
            return self.head(x)

    model, mesh = Model(), init_device_mesh("cpu", (2,))
    if mode == "root":
        fully_shard(model, mesh=mesh)
    else:
        shard_by_layer(model, mesh)
        weight = model.blocks[0].weight
        assert weight.shape == (8, 8) and weight.to_local().shape == (4, 8)  # cut along dim 0
    with torch.profiler.profile() as profile:
        model(torch.randn(4, 8)).sum().backward()
    count = {e.key: e.count for e in profile.key_averages()}
    got = count.get("c10d::_allgather_base_", 0), count.get("c10d::_reduce_scatter_base_", 0)
    # three blocks gathered twice and the root once; one reduce-scatter per group
    assert got == ((1, 1) if mode == "root" else (7, 4)), got
    dist.destroy_process_group()


if sys.argv[1:2] == ["worker"]:
    worker(int(sys.argv[2]), sys.argv[3], sys.argv[4])
else:
    env = dict(os.environ)
    if sys.platform == "linux":
        env.setdefault("GLOO_SOCKET_IFNAME", "lo")
    for mode in ("layers", "checkpoint", "root"):
        with tempfile.TemporaryDirectory() as folder:
            store = os.path.join(folder, "store")
            ranks = [subprocess.Popen([sys.executable, __file__, "worker", str(r), store, mode],
                                      env=env, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
                     for r in range(2)]
            errors = [p.communicate(timeout=240)[1].decode() for p in ranks]
            assert all(p.returncode == 0 for p in ranks), errors
    print("ok")
