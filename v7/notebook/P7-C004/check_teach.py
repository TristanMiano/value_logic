"""Cross-check the school and signed two-way student implementation."""
from learn import Class, fit, tensor, diff, ridge, earn, DEVICE
import torch
import numpy as np


def check():
    rng = np.random.default_rng(17)
    x = tensor(rng.normal(size=(512, 2, 64)))
    y = x[..., :4].permute(2, 0, 1).unsqueeze(-1).contiguous()
    snapshots = []
    for netcount in (4, 1):
        model = Class(64, [32]*3, netcount, 1, 72)
        for k in fit(model, x, y[:netcount], (0, 6, 12, 48), 21, graph=netcount > 1):
            a = model.features(x, (2,))[0][0].clone()
            if netcount == 4:
                snapshots.append(a)
            else:
                print('single vs batch', k, (a-snapshots[0]).abs().max().item())
                torch.testing.assert_close(a, snapshots.pop(0), rtol=5.e-4, atol=2.e-4)
    model = Class(64, [32]*3, 2, 1, 44)
    with torch.no_grad():
        model.weights[-1][1].neg_()
    label = torch.stack([y[0], -y[0]])
    for k in fit(model, x, label, (0, 64), 21):
        a, h = model.features(x, (2,))
        print('mirrored', k, (a[0]+a[1]).abs().max().item(), (h[0]-h[1]).abs().max().item())
        torch.testing.assert_close(a[0], -a[1])
        torch.testing.assert_close(h[0], h[1])
    d = diff(h)
    w = diff(x)[:, :3]
    prediction = ridge(d[:, :64], w[:64], d[:, 64:])
    # Independent numpy solution of the augmented least-squares problem.
    z = d[0, :64].cpu().numpy().astype(float)
    reg = .15*(z*z).sum()/32
    b = np.linalg.lstsq(np.vstack([z, np.eye(32)*np.sqrt(reg)]),
                        np.vstack([w[:64].cpu(), np.zeros((32, 3))]), rcond=None)[0]
    p = d[0, 64:].cpu().numpy()@b
    np.testing.assert_allclose(p, prediction[0].cpu(), rtol=1.e-5, atol=1.e-5)
    assert torch.equal(earn(prediction, w[64:]), earn(-prediction, -w[64:]))
    print('OK', DEVICE)


if __name__ == '__main__':
    check()
