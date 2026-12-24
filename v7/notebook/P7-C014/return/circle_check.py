"""Reconstruct the disputed bounded offers without propagating differences.
From this directory run python -B circle_check.py. Codex (GPT-6), P7-C014.
"""
import csv
import numpy as np

n = 16384
horiz = 512
widths = [2.5, 4., 8.]


def wrap(y, length):
    return (y + length/2) % length - length/2


def local():
    for length in widths:
        for q in np.arange(9)/8:
            th = np.linspace(-1, 1, 127)
            b = th/(1.5+q*q)
            z = np.linspace(-length/2, length/2, 2401)
            val = wrap(z-th[:, None], length)**2+(.5+q*q)*z**2
            opt = (b-th)**2+(.5+q*q)*b**2
            assert np.all(val.min(1) >= opt-1.e-12)
            second = (1-q)*z**2+q*wrap(z-b[:, None], length)**2
            assert np.all(second.min(1) >= q*(1-q)*b**2-1.e-12)


def replay():
    g = np.random.default_rng([714804, 628])
    grid = np.arange(8, -1, -1)/8
    den = 1.5+grid**2
    charge = np.stack([grid < 1, 1-grid])*(16/120)
    x = np.zeros((2, 2, n, 8))
    x[:, 0, :, 0], x[:, 0, :, -1] = .8, .6
    x[:, 1] = -x[:, 0]
    held = np.zeros(x.shape[:-1], dtype=bool)
    for t in range(horiz):
        u = g.normal(size=(n, 8))
        u /= np.sqrt(np.sum(u*u, axis=-1, keepdims=True))
        gap = x.copy()
        gap[..., 1:] = 0.
        # Expected reduction in squared error minus the review charge.
        gain = 1/den - (1.5*(1-grid)**2/den)*gap[..., :1]**2
        idx = np.argmax(gain-charge[:, None, None], axis=-1)
        held |= idx == 8
        q = grid[idx][..., None]
        adj = (u + (q*(1-q))*gap)/(1.5+q*q)
        x += q*adj-(1-q)*gap
        # Normalize locations in blocks for each possible circumference.
        if t % 64 == 63:
            # Their common period is 40. All three wrap operations are preserved.
            x[..., 1:] = wrap(x[..., 1:], 40.)
    with open('tables/circles.csv') as f:
        for row in csv.DictReader(f):
            p = int(row['fee'] == 'share')
            flip = int(row['flipped'])
            z = x[p, 0]-x[p, 1-flip]
            if flip:
                z[:, 0] = 2*x[p, 0, :, 0]
                z[:, -1] = 1.2
            z[:, 1:] = wrap(z[:, 1:], float(row['length']))
            finish = held[p, 0] & held[p, 1-flip]
            val = (z*z).sum(-1)/16
            assert int(row['settled']) == finish.sum()
            assert abs(val.mean()-float(row['price'])) < 1.e-10
            assert int(row['joint']) == ((val>.25+1.e-10/16)&finish).sum()
            assert int(row['farther']) == (val>.25+1.e-10/16).sum()


if __name__ == '__main__':
    local()
    replay()
    print('All conditional counts and 12 mean prices match.')
