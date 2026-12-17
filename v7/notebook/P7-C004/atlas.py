"""Aggregate one fixed panel per index. Keep methods and variants separate."""
import sys
from pathlib import Path
import numpy as np
from prizes import BASIS, FAMILIES
from summary import table, contrasts, interval


class Results:
    def __init__(self, work, suite, ids, recipe='atlas', sizes=(6, 8, 10), widths=(32, 128)):
        self.n = sizes
        self.d = widths
        self.ids = ids
        rows = []
        model = None
        rejected = []
        for k in ids:
            for n in sizes:
                dest = Path(work)/suite/str(n)/str(k)
                with np.load(dest/'lessons.npz') as panel:
                    rejected.append([int(panel[tag+'omit']) for tag in ('teach','student','price','grade')])
                for d in widths:
                    with np.load(dest/f'{recipe}{d}.npz') as data:
                        index = list(zip(data['tag'], data['step'], data['layer']))
                        if model is None:
                            model = index
                            self.s = data['sizes'].tolist()
                        assert index == model and data['sizes'].tolist() == self.s
                        rows.append([data['gains'], data['probe'], data['school'], data['sd']])
        axes = (len(ids), len(sizes), len(widths))
        self.reject = np.array(rejected).reshape(*axes[:2], 4)
        self.g, self.h, self.fit, self.scale = [
            np.stack(v).astype(float).reshape(*axes, *v[0].shape) for v in zip(*rows)]
        self.ix = dict(zip(model, range(len(model))))
        assert len(self.ix) == len(model)
        assert np.isfinite(self.g).all()
        # axes = panel id, board size, width, method, student count, split, family
        self.by = self.g.reshape(*self.g.shape[:-1], len(FAMILIES), -1).mean(-1)
        self.structured = self.by[..., :-1].mean(-1)

    def keys(self, name, age=512, layer=2, signs=True):
        if (name, -1, -1) in self.ix:
            return [self.ix[name, -1, -1]]
        i = [self.ix[name, age, layer]]
        other = 'minus_'+name, age, layer
        if signs and other in self.ix:
            i.append(self.ix[other])
        return i

    def view(self, name, age=512, layer=2, s=256, split=1, signs=True, prize=None):
        if prize is None:
            prize = self.structured
        idx = self.keys(name, age, layer, signs)
        return np.take(prize, idx, axis=3)[:, :, :, :, self.s.index(s), split].mean(axis=3)

    def pooled(self, *args, **kw):
        return self.view(*args, **kw).mean((1, 2))

    def tests(self):
        civic = (self.pooled('corner')+self.pooled('border'))/2
        victory = self.pooled('victory')
        return [
            ('rim_vs_victory', civic-victory, '>', .0005),
            ('victory_vs_shuffle', victory-self.pooled('permuted'), '>', .0005),
            ('joint_vs_victory', self.pooled('joint')-victory, '>', .0005),
            ('tactics_vs_rim', self.pooled('now')-civic, '>', .0005),
            ('early_vs_late_layer', self.pooled('victory', 2048, 0, 1024)-
             self.pooled('victory', 2048, 2, 1024), '>', .0005)]

    def profiles(self):
        profile = []
        by_size = []
        for name in (*BASIS, 'joint', 'permuted', 'now', 'square', 'cells', 'delta'):
            b = self.view(name, prize=self.by)
            g = b[..., :-1].mean(-1)
            facts = dict(zip(FAMILIES, b.mean((0, 1, 2))))
            plus = self.pooled(name, signs=False)
            profile.append(dict(teacher=name, **interval(g.mean((1, 2))),
                                plus=plus.mean(),
                                minus=2*g.mean()-plus.mean() if ('minus_'+name, 512, 2) in self.ix else np.nan,
                                **facts))
            for i, n in enumerate(self.n):
                for j, width in enumerate(self.d):
                    by_size.append(dict(teacher=name, size=n, width=width,
                                        **interval(g[:, i, j])))
        return sorted(profile, key=lambda r: -r['mean']), by_size

    def timepoints(self):
        paths = []
        for name in ('victory', 'margin', 'border', 'corner', 'perimeter',
                     'refusal', 'own_options', 'security', 'permuted', 'joint'):
            for age in (0, 64, 512, 2048):
                if name == 'joint' and not age:
                    continue
                for layer in (0, 2):
                    ix = self.keys(name, age, layer)
                    by_size = np.take(self.structured[..., 1], ix, 3).mean(3)
                    score = np.take(self.fit, ix, 3).mean(3)
                    for i, n in enumerate(self.n):
                        for j, w in enumerate(self.d):
                            v = by_size[:, i, j]
                            paths.append(dict(size=n, width=w, signal=name, steps=age,
                                              layer=layer+1, contrast_mse=score[:, i, j, 0].mean(),
                                              own_gain=score[:, i, j, 1].mean(),
                                              **{f'p{s}': v[:, l].mean()
                                                 for l, s in enumerate(self.s)}))
        return paths

    def export(self, work, prefix):
        ranking, parts = self.profiles()
        table(work, prefix+'_profile', ranking)
        table(work, prefix+'_worlds', parts)
        table(work, prefix+'_time', self.timepoints())
        table(work, prefix+'_loss', [
            dict(size=n, **dict(zip(('teach', 'fit', 'price', 'grade'),
                                    self.reject[:, i].sum(0))))
            for i, n in enumerate(self.n)])
        contrasts(work, prefix, self.tests(), True)


if __name__ == '__main__':
    work = sys.argv[1]
    Results(work, 'basic', list(range(10, 34))).export(work, 'atlas')
