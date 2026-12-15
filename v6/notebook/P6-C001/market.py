"""P6-C001. Laboratory for learning whether to review a decision.

Portable numpy data generator and evaluation. PyTorch is required only for
fits. A row of an outer batch is a completely separate training run.
Quantities reported in reward units (one per success); never scaled errors.
"""
from dataclasses import dataclass
import numpy as np


W = np.array([[.08, .32, .60], [.60, .32, .08]])
DUP = W[[0, 0]]
SCALE = np.array([.42, .42, .42, .5, 1., 1.])


def rng(seed, stream):
    return np.random.default_rng([seed, stream])


def inputs(seed, stream, n, held=False):
    """iid uniform, conditional on inclusion/exclusion of two orthants."""
    z = rng(seed, stream)
    v = z.uniform(-1., 1., (n, 6))
    signs = np.array([[1, -1, 1], [1, 1, 1], [1, 1, -1], [-1, 1, 1]])
    v[:, :3] = (abs(v[:, :3]) * z.choice([-1, 1], (n, 1)) *
                (signs[0] if held else signs[z.integers(1, 4, n)]))
    return v


def rotation(seed):
    q, upper = np.linalg.qr(rng(seed, 1).normal(size=(6, 6)))
    return q * np.sign(upper.diagonal())


def target(v, w, task="review"):
    a = v[..., :3] * SCALE[:3] - v[..., 3:4] * SCALE[3]
    gross = a.clip(min=0.) @ w.T
    direct = (a @ w.T).clip(min=0.)
    if task == "direct":
        return direct
    if task == "gross":
        return gross
    if task == "policy":
        # The last measurement supplies the review fee in this condition.
        return (gross - direct > (v[..., 5:6] + 1.)*.10).astype(float)
    if task == "review":
        return gross - direct
    raise KeyError(task)


@dataclass(frozen=True)
class Spec:
    seed: int
    clients: str = "both"
    task: str = "review"
    penalty: float = 0.
    init: str = "random"

    @property
    def w(self):
        return {"both": W, "dup": DUP, "one": W[:1]}[self.clients]

    @property
    def scale(self):
        return {"review": 10., "policy": 1.}.get(self.task, 3.)


@dataclass
class Fit:
    spec: Spec
    q: np.ndarray
    u: np.ndarray
    b: np.ndarray
    a: np.ndarray
    intercept: np.ndarray

    @property
    def d(self):
        """Price coefficients, in the original units."""
        return self.q[3] @ self.u / SCALE[3]

    def hidden(self, v):
        return (v @ self.q @ self.u + self.b).clip(min=0.)

    def predict(self, v):
        return self.hidden(v) @ self.a + self.intercept

    @property
    def jumps(self):
        return self.a * np.abs(self.d[:, None])


def ideal(spec):
    """Implement the correct quote with no training. Left-facing rights."""
    w, q = spec.w, rotation(spec.seed)
    reports = np.eye(3)
    rows = np.eye(len(w))
    costs = np.vstack([reports, w])
    a = np.vstack([w.T, -rows])
    left = {"review": slice(None), "gross": slice(3), "direct": slice(3, None)}[spec.task]
    a = a[left] if spec.task != "direct" else rows
    u = np.column_stack([costs, -np.ones(len(costs)), np.zeros((len(costs), 2))])
    u = ((u[left] * SCALE).T)
    return Fit(spec, q, q.T @ u, np.zeros(len(a)), a, np.zeros(len(w)))


def init_params(spec, width):
    z = rng(spec.seed, 2)
    u = z.normal(0., (2/6)**.5, (6, width))
    b = z.normal(0., .12, width)
    a = z.normal(0., width**-.5, (width, 2))[:, :len(spec.w)]
    if spec.init == "zero":
        a = np.zeros_like(a)
    elif spec.init == "center":
        b *= 0.
    elif spec.init != "random":
        raise ValueError(spec.init)
    return u, b, a, np.zeros(len(spec.w))


def fit_many(specs, width=24, batches=256, batch_size=256, epochs=12,
             peak=.009, device="cpu", keep=()):
    """Train with shared example order within seed, no cross-fit operations.

    One epoch visits each of batches*batch_size examples once, with a
    deterministic shuffle of batches for each epoch. Model-specific losses
    are summed; gradients and optimizer states are strictly independent.
    """
    import torch
    torch.set_num_threads(1)
    torch.backends.cuda.matmul.allow_tf32 = False

    def arr(x):
        return torch.as_tensor(np.stack(x), dtype=torch.float32, device=device)

    if len({len(p.w) for p in specs}) > 1:
        raise ValueError("Pack together only configurations with same output shape")
    data = {p.seed: inputs(p.seed, 3, batches * batch_size) for p in specs}
    xs = arr([data[p.seed] @ rotation(p.seed) for p in specs])
    ys = arr([target(data[p.seed], p.w, p.task) * p.scale for p in specs])
    scale = arr([p.scale for p in specs])[:, None]
    pen = arr([p.penalty for p in specs])
    dir_k = arr([rotation(p.seed)[3] for p in specs])[:, None, :] / SCALE[3]
    policy = all(p.task == "policy" for p in specs)
    if not policy and any(p.task == "policy" for p in specs):
        raise ValueError("Use a separate pack for policy training")
    has_penalty = any(p.penalty for p in specs)
    xs = xs.reshape(len(specs), batches, batch_size, -1).transpose(0, 1).contiguous()
    ys = ys.reshape(len(specs), batches, batch_size, -1).transpose(0, 1).contiguous()
    pars = [arr(parts).requires_grad_() for parts in zip(*(init_params(p, width) for p in specs))]
    u, b, a, intercept = pars
    optimizer = torch.optim.Adam(pars, lr=peak, fused=device == "cuda")
    order = rng(161, 4)
    for epoch in range(epochs):
        # Constant first half. Cosine tail with a small final step.
        phase = max(0., (epoch + 1) * 2 / epochs - 1)
        optimizer.param_groups[0]["lr"] = peak * (.02 + .98 * np.cos(phase*np.pi/2)**2)
        for j in order.permutation(batches):
            optimizer.zero_grad(set_to_none=True)
            h = torch.relu(torch.bmm(xs[j], u) + b[:, None, :])
            pred = torch.bmm(h, a) + intercept[:, None, :]
            if policy:
                loss = torch.nn.functional.binary_cross_entropy_with_logits(
                    pred, ys[j], reduction="none").mean((1, 2))
            else:
                loss = ((pred - ys[j])**2).mean((1, 2))
            if has_penalty:
                jump_size = a.norm(dim=2) * torch.bmm(dir_k, u)[:, 0, :].abs() / scale
                loss = loss + pen * jump_size.sum(1)
            loss.sum().backward()
            optimizer.step()
        if epoch + 1 in keep or epoch + 1 == epochs:
            cpu = [v.detach().cpu().double().numpy() for v in pars]
            yield epoch + 1, [Fit(s, rotation(s.seed), *params)
                              for s, params in zip(specs, zip(*cpu))]


def at(v, price):
    z = v.copy()
    z[..., 3] = 2*price - 1
    return z


def unscale(fit):
    """Convert the optimizer's training units to reward."""
    return Fit(fit.spec, fit.q, fit.u, fit.b, fit.a / fit.spec.scale,
               fit.intercept / fit.spec.scale)


def directions(fit, w=W):
    # Always compare to the panel being tested, including negative controls.
    J = np.vstack([w.T, -np.eye(len(w))])
    v = J / np.linalg.norm(J, axis=1, keepdims=True)
    groups = np.eye(len(J))[(fit.a @ v.T).argmax(axis=1)]
    return J, groups


def group_response(fit, v, w=W, groups=None):
    """Use the actual changes in the head as k goes from zero to one."""
    J, g = directions(fit, w)
    if groups is not None:
        g = groups
    hidden_delta = fit.hidden(at(v, 1.)) - fit.hidden(at(v, 0.))
    native = np.einsum("nj,ji,jl->nil", hidden_delta, g, fit.a)
    correction = g.T @ (fit.a * (-fit.d).clip(min=0.)[:, None])
    projected = ((native + correction) * J).sum(-1) / (J**2).sum(-1)
    return 1 - projected, native


def rates(v):
    return .5 + .42*v[:, :3]


def diagnostics(fit, held=True, n=2048):
    s = fit.spec
    v = inputs(s.seed, 10+int(held), n, held)
    error = np.mean((fit.predict(v) - target(v, s.w, s.task))**2)
    stats = {"quote": np.sqrt(error), "cost": np.linalg.norm(fit.jumps, axis=1).sum()}
    if len(s.w) != 2:
        return stats
    J, g = directions(fit)
    sizes = (g.T @ fit.jumps * J).sum(-1) / (J**2).sum(-1)
    x = rates(v)
    y, native = group_response(fit, v)
    y = y[:, :3]
    stats["mass_err"] = np.mean(abs(sizes - 1))
    stats["native"] = .5*np.mean((y.clip(0, 1) - x)**2)
    stats["center"] = .5*np.mean(((y - y.mean(0) + .5).clip(0, 1) - x)**2)
    stats["best"] = np.mean(x.max(1) - x[np.arange(n), y.argmax(1)])
    recipient = v.copy()
    recipient[np.arange(n), np.arange(n) % 3] *= -1
    _, other = group_response(fit, recipient)
    d = x - rates(recipient)
    expected = -np.column_stack([d, d @ W.T])[:, :, None] * J
    stats["contrast"] = (np.mean((native - other - expected)**2) /
                         np.mean(expected**2))**.5
    stats["mass"] = sizes
    return stats


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Development trials only")
    parser.add_argument("--width", type=int, default=24)
    parser.add_argument("--epochs", type=int, default=12)
    parser.add_argument("--batches", type=int, default=256)
    parser.add_argument("--n", type=int, default=8)
    parser.add_argument("--device", default="cpu")
    parser.add_argument("--init", default="random")
    parser.add_argument("--peak", type=float, default=.009)
    parser.add_argument("--penalties", type=float, nargs="+", default=[0., .001, .01])
    a = parser.parse_args()
    specs = [Spec(seed=seed, init=a.init, penalty=p) for p in a.penalties
             for seed in range(1, 1+a.n)]
    assert diagnostics(ideal(specs[0]))["contrast"] < 1e-10
    for epoch, fits in fit_many(specs, width=a.width, epochs=a.epochs, peak=a.peak,
                                device=a.device, batches=a.batches, keep=(1, 4)):
        for p in a.penalties:
            ds = [diagnostics(unscale(fit)) for fit in fits if fit.spec.penalty == p]
            print(epoch, p, *[f"{key}={np.mean([d[key] for d in ds]):.5g}"
                              for key in ds[0] if key != "mass"], flush=True)
            if epoch == a.epochs:
                print("  mean group size relative to target",
                      np.mean([d["mass"] for d in ds], 0).round(3))
