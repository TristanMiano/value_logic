"""Independent CPU/float64 check with a linear layer and torch.optim.Adagrad."""

import numpy as np
import torch

from public_retraining import Judge, PRIVATE, PUBLIC, RECTANGLE, TOLERANCE, trajectory


def run(targets, method, start):
    layer = torch.nn.Linear(3, 1, bias=False, dtype=torch.float64)
    features = torch.from_numpy(PUBLIC)
    private = torch.from_numpy(PRIVATE)
    with torch.no_grad():
        layer.weight.copy_(torch.from_numpy(Judge.with_price(start).weights))
    make_opt = lambda: torch.optim.Adagrad(layer.parameters(), lr=.15,
                                             initial_accumulator_value=.01, eps=0.)
    optimizer = make_opt()
    prices = [layer(private).item()]
    for target in targets:
        if method == "reset":
            optimizer = make_opt()
        y = torch.tensor(target, dtype=torch.float64)
        for step in range(30_001):
            residual = layer(features).flatten() - y
            if residual.detach().abs().max().item() <= TOLERANCE:
                break
            if step == 30_000:
                raise AssertionError("Public target did not converge")
            optimizer.zero_grad()
            (residual.square().sum() / 2).backward()
            optimizer.step()
        prices.append(layer(private).item())
    return prices


if __name__ == "__main__":
    print("PyTorch", torch.__version__, "CPU double precision")
    for name, targets in (("rectangle", RECTANGLE),
                          ("triangle", ((1., 0.), (1., 1.), (0., 0.)))):
        for method in ("adagrad", "reset"):
            for start in (-.2, .2):
                prices = run(targets, method, start)
                reference, _ = trajectory(Judge.with_price(start), targets, method)
                assert np.allclose(prices, reference, rtol=0, atol=2e-9)
                print(name, method, start, "final price", round(prices[-1], 6))
