"""Controlled transfer on two-way actions, with whole panel regeneration."""
import numpy as np
from pathlib import Path
from prizes import basis, beneficiaries, schedules, targets, BASIS, FAMILIES


def compress(dest, n, k, seed=741, count=12):
    prizes = schedules(n, k, count, seed)
    sets = []
    out = {}
    for part in ('teach', 'student', 'price', 'grade'):
        with np.load(dest/(part+'.npz')) as ds:
            x, a, y, z, t = (ds[u] for u in 'xayzt')
            b = basis(x, y, z, t)
            if not sets:
                scale = beneficiaries(z[:4096], t[:4096], prizes)
            else:
                sets.append(targets(z, t, prizes, scale))
            if part == 'teach':
                sets.append(None)
            out.update({part+key: val for key, val in zip('xayb', (x, a, y, b))})
            out[part+'omit'] = ds['rejected']
    out['goals'] = np.concatenate(sets[1:])
    np.savez(dest/'lessons.npz', **out)


class Panel:
    def __init__(self, work, suite, n, k, count=12, seed=741):
        self.n, self.k = n, k
        self.dest = Path(work)/suite/str(n)/str(k)
        if not (self.dest/'lessons.npz').exists():
            compress(self.dest, n, k, seed, count)
        self.data = dict(np.load(self.dest/'lessons.npz'))
        self.names = ('student', 'price', 'grade')
        self.nfit, self.nprice, self.ntest = [len(self.data[h+'x']) for h in self.names]
        self.id = self.nfit+self.nprice
        self.prize = self.data['goals']
        assert len(self.prize) == self.id+self.ntest
        self.count = self.prize.shape[-1]//len(FAMILIES)
        assert count == self.count
        self.xt, self.at, self.yt, self.bt = [self.data['teach'+v] for v in 'xayb']
        self.x, self.a, self.y, self.b = [
            np.concatenate([self.data[h+i] for h in self.names]) for i in 'xayb']
        self.sn = np.random.SeedSequence([88211, k, n, seed]).generate_state(12).tolist()

    def units(self):
        return self.bt.mean((0, 1), dtype=float), self.bt.std((0, 1), dtype=float)


if __name__ == '__main__':
    import sys
    work, suite, *jobs = sys.argv[1:]
    for job in jobs:
        n, k = divmod(int(job), 1000)
        compress(Path(work)/suite/str(n)/str(k), n, k)
