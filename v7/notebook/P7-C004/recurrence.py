"""Analyze the registered teacher-by-layer recurrence sweep."""
import sys
from pathlib import Path
from math import log
import numpy as np
from scipy.optimize import brentq
from scipy.special import rel_entr
from summary import table, interval


def bernoulli_bounds(n, cells):
    # Under independence with potentially different means, upper and lower
    # tails are at most exp(-n D(rate || average probability)).
    boundary = log(2*cells/.05)/n
    out = []
    for k in range(n+1):
        p = k/n
        def eq(q):
            return rel_entr(p, q)+rel_entr(1-p, 1-q)-boundary
        left = 0 if k == 0 else brentq(eq, 0, p)
        right = 1 if k == n else brentq(eq, p, 1)
        out.append([left, right])
    return np.array(out)


class Runs:
    def __init__(self, work, suite, sizes=(6, 8, 10), ids=range(10, 34), widths=(32, 128)):
        self.n, self.ids, self.w = sizes, list(ids), widths
        raw, self.tags = [], None
        for n in sizes:
            for k in ids:
                for width in widths:
                    dest = Path(work)/suite/str(n)/str(k)
                    z = np.load(dest/f'stable{width}.npz')
                    if self.tags is None:
                        self.tags, self.steps = z['tags'].tolist(), z['ages'].tolist()
                    assert z['tags'].tolist() == self.tags and z['ages'].tolist() == self.steps
                    raw.append([z[field] for field in ('scores', 'diagnostics', 'prices', 'random', 'excluded')])
                    z.close()
        shape = len(sizes), len(ids), len(widths)
        self.s, self.d, self.p, self.r, self.removed = [
            np.stack(v).astype(float).reshape(*shape, *v[0].shape) for v in zip(*raw)]
        # board, index, width, teacher, age, hidden layer, intervention, measurement
        assert self.s.shape[-2:] == (5, 7)
        assert self.d.shape[-1] == 12
        assert self.r.shape[-1] == 7
        assert self.p.shape[-1] == 96
        np.testing.assert_allclose(self.p.mean(-1), self.d[..., :2], atol=1.e-7)
        self.pairs = len(sizes)*len(ids)
        self.cells = int(np.prod(self.s.shape[2:6]))
        self.bounds = bernoulli_bounds(self.pairs, self.cells)

    def entries(self):
        for w, width in enumerate(self.w):
            for t, tag in enumerate(self.tags):
                for a, step in enumerate(self.steps):
                    for l in range(self.s.shape[5]):
                        ix = (slice(None), slice(None), w, t, a, l)
                        info = dict(teacher=tag, width=width, layer=l+1, step=step)
                        yield (info, self.s[ix], self.d[ix], self.r[:, :, w, 0, l, :])

    def report(self, work, prefix):
        summary, detail = [], []
        for info, s, d, r in self.entries():
            z = s[..., 3, :]
            def count(g, f):
                return ((z[..., 0] >= g)&(z[..., 1] >= g)&(z[..., 2] >= f))
            passed = count(.75, .8)
            k = passed.sum()
            lower, upper = self.bounds[k]
            mean = np.nanmean(z, axis=(0,1))
            diag = np.mean(d, axis=(0,1))
            summary.append(dict(**info, passes=k, total=self.pairs, lower=lower, upper=upper,
                                defined=np.isfinite(z[..., :3]).all(-1).sum(),
                                soft=count(.50, .70).sum(), strict=count(.90, .90).sum(),
                                board=mean[0], move=mean[1], agree=mean[2],
                                high=mean[3], predicted=mean[4],
                                rms=mean[5], absolute=mean[6], random=np.mean(r[..., 1]),
                                init=np.mean(s[..., 0, 1]), order=np.mean(s[..., 1, 1]),
                                data=np.mean(s[..., 2, 1]), other=np.mean(s[..., 4, 1]),
                                price=(diag[0]+diag[1])/2, sd=diag[2], direct=diag[3],
                                translated=diag[4], reused=diag[5], r2=diag[6],
                                own=diag[7], cosine=diag[8], change=diag[9],
                                permute=diag[10], dimension=diag[11]))
            for i, n in enumerate(self.n):
                detail.append(dict(**info, board_size=n, passes=passed[i].sum(), total=len(self.ids),
                                   board=z[i, :, 0].mean(), move=z[i, :, 1].mean(),
                                   agree=z[i, :, 2].mean(), high=z[i, :, 3].mean(),
                                   move10=np.quantile(z[i, :, 1], .1), move90=np.quantile(z[i, :, 1], .9),
                                   random=r[i, :, 1].mean(),
                                   native=d[i, :, :2].mean(), translated=d[i, :, 4].mean(),
                                   transfer_sd=d[i, :, 2].mean()))
        table(work, prefix, summary)
        table(work, prefix+'_each', detail)


if __name__ == '__main__':
    Runs(sys.argv[1], 'basic').report(sys.argv[1], 'stability')
