"""Independent neural sensors of the gain regime. No feedback about appointments."""
import argparse
import csv
from pathlib import Path

import numpy as np
import torch
from torch.nn.functional import binary_cross_entropy_with_logits

SEED = 14824
SIGNS = ((np.arange(1024)[:, None] >> np.arange(10)) % 2) * 2 - 1
LOUD = SIGNS[:, :3].prod(axis=1) > 0


def world(index):
    rng = np.random.default_rng([SEED, index])
    rotation, r = np.linalg.qr(rng.normal(size=(10, 10)))
    rotation *= np.sign(np.diag(r))[None, :]
    obs = SIGNS @ rotation
    order = np.stack([rng.permutation(1024) for _ in range(2)])
    return obs, order


def encode(bits):
    return np.packbits(bits).tobytes().hex()


def decode(s):
    return np.unpackbits(np.frombuffer(bytes.fromhex(s), dtype=np.uint8))


def network(x, y, width, indices):
    spatial = []
    for index in indices:
        rng = np.random.default_rng([SEED, index, width, 1])
        spatial.append([rng.normal(size=(10, width)) * np.sqrt(.2),
                        rng.normal(size=(1, width)) * .05,
                        rng.normal(size=(width, 1)) / np.sqrt(width),
                        np.zeros((1, 1))])
    weights = [torch.tensor(np.stack(group), requires_grad=True) for group in zip(*spatial)]
    w, b, v, c = weights
    opt = torch.optim.Adam(weights, lr=.025, foreach=False)

    def logits(z):
        return (torch.relu(z.bmm(w) + b).bmm(v) + c).squeeze(-1)

    for step in range(1, (4608 if width == 2 else 192) + 1):
        opt.zero_grad(set_to_none=True)
        loss = binary_cross_entropy_with_logits(logits(x[:, :512]), y[:, :512], reduction="none")
        loss.mean(dim=1).sum().backward()
        opt.step()
        if step == 192 or step == 4608:
            with torch.no_grad():
                yield step, (logits(x) >= 0).numpy()


def run(out, districts=128):
    with out.open('w', encoding='utf8', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(['district','side','width','steps','train','test','dark','light','signal'])
        for low in range(0, districts, 32):
            indices = range(2*low, min(2*low+64, 2*districts))
            pairs = [world(i) for i in range(low, low+len(indices)//2)]
            order = np.concatenate([o for x, o in pairs])
            x = torch.tensor(np.concatenate([x[o] for x, o in pairs]))
            y = torch.tensor(LOUD[order], dtype=x.dtype)
            for width in (2, 48):
                for steps, outbits in network(x, y, width, indices):
                    for idx, i, pred in zip(indices, order, outbits):
                        bits = np.empty_like(pred)
                        bits[i] = pred
                        correct = bits == LOUD
                        writer.writerow([idx // 2, idx % 2, width, steps,
                                         correct[i[:512]].mean(), correct[i[512:]].mean(),
                                         bits[~LOUD].mean(), bits[LOUD].mean(), encode(bits)])
                    f.flush()
                    print("Districts from", low, width, steps, flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    parser.add_argument("--threads", type=int, default=6)
    args = parser.parse_args()
    torch.set_num_threads(args.threads)
    torch.use_deterministic_algorithms(True)
    run(args.output)
