"""One treatment panel. Paired assignments, equal opportunity to learn."""
from pathlib import Path
import sys
import time
import numpy as np
import torch
from learn import Class, encode, raw, calibrate, tensor, diff, fit, ridge, earn, DEVICE
from academy import Panel, BASIS, FAMILIES


class Study:
    def __init__(self, panel):
        self.p = panel
        self.train = tensor(encode(panel.yt))
        self.test = tensor(encode(panel.y))
        self.reward = tensor(panel.prize)
        self.mu, self.sd = calibrate(panel.bt)
        self.basis = tensor((panel.bt-self.mu)/self.sd)
        self.truth = tensor((panel.b-self.mu)/self.sd)
        self.seed = panel.sn

    def labels(self, recipe):
        """Return teacher names and train/test supervision, plus mixture names."""
        plus = list(BASIS)
        rng = np.random.default_rng(self.seed[2])
        if recipe == 'atlas':
            pairs = list(range(len(BASIS)))
        elif recipe == 'pilot':
            pairs = [0, 1, 3, 4, 5, 16, 22, 23, 24, 26, 27, 29]
        else:
            raise ValueError(recipe)
        names = plus + ['minus_'+BASIS[i] for i in pairs] + ['permuted']
        def targets(b):
            # Preserve the exact training distribution of shuffled whole-pair labels.
            shuffled = b[rng.permutation(len(b)), :, :1]
            y = torch.cat((b, -b[..., pairs], shuffled), 2)
            return y.permute(2, 0, 1).unsqueeze(-1).contiguous()
        return names, targets(self.basis), targets(self.truth)

    def control(self):
        p = self.p
        for key, val in raw(p.x, p.a, p.y, p.b).items():
            v = tensor(val)
            if key == 'now':
                v = v/tensor(self.sd[22:])
            yield key, diff(v.unsqueeze(0))

    def student(self, d, sizes, reg=.15, normalize=False, probe=False):
        """Report grades on disjoint price/grade positions. Include the
        ability to estimate alternative consequences on the same contrasts.
        """
        y = diff(self.reward)
        if probe:
            y = torch.cat((y, diff(self.truth)), 1)
        c = self.p
        qry = d[:, c.nfit:]
        out = []
        for s in sizes:
            assert s <= c.nfit
            z = ridge(d[:, :s], y[:s], qry, reg=reg, normalize=normalize)
            gain = earn(z, y[c.nfit:])
            out.append(torch.stack((gain[:, :c.nprice].mean(1),
                                    gain[:, c.nprice:].mean(1)), dim=1))
        return torch.stack(out, dim=1)

    def fits(self, n, head, widths, checkpoints, seed, x=None, **fit_kw):
        """n is the number of teachers, optionally with vector supervision."""
        tr = self.train if x is None else x
        batch = Class(tr.size(-1), widths, n, head.shape[-1], seed)
        steps = fit(batch, tr, head, checkpoints, self.seed[1], **fit_kw)
        for step in steps:
            yield step, batch


def check_state(v):
    assert all(torch.isfinite(a).all() for a in v)


def rate(study, bank, label, steps, sizes, record, save_layers=(0, 2)):
    names, y, yt = label
    for step, batch in steps:
        pred, *codes = batch.features(study.test, save_layers)
        test = slice(study.p.id, None)
        rel = (diff(pred)-diff(yt)).square().mean(2)
        pick = earn(diff(pred), diff(yt)).mean(2)
        if yt.shape[-1] == 1:
            fit = torch.stack((rel[:, test].mean(1), pick[:, test].mean(1),
                               diff(yt)[:, test].abs().mean((1, 2))*.5), -1)
        else:
            fit = torch.full((len(names), 3), torch.nan, device=DEVICE)
        for layer, code in zip(save_layers, codes):
            grades = study.student(diff(code), sizes, probe=True)
            record.extend((tag, step, layer) for tag in names)
            bank[0].append(grades.cpu().numpy())
            bank[1].append(fit.cpu().numpy())


def evaluate(study, recipe='pilot', widths=(64,)*3, checkpoints=(0, 64, 512, 2048),
             sizes=(64, 256, 1024), save_layers=(0, 2), single_limit=32):
    names, y, yt = study.labels(recipe)
    data = []
    scores, school = [], []
    bank = (scores, school)
    for key, d in study.control():
        data.append((key, -1, -1))
        scores.append(study.student(d, sizes, probe=True).cpu().numpy())
        school.append(np.full((1, 3), np.nan))
    for i in range(0, len(names), single_limit):
        part = slice(i, i+single_limit)
        labels = (names[part], y[part], yt[part])
        steps = study.fits(len(labels[0]), y[part], widths, checkpoints, study.seed[0])
        rate(study, bank, labels, steps, sizes, data, save_layers)
    joint = (['joint'], study.basis[None], study.truth[None])
    rate(study, bank, joint,
         study.fits(1, joint[1], widths, checkpoints[1:], study.seed[0]),
         sizes, data, save_layers)
    tag, step, layer = map(np.array, zip(*data))
    gains = np.concatenate(scores)
    assert np.isfinite(gains).all()
    goals = len(FAMILIES)*study.p.count
    return dict(tag=tag, step=step, layer=layer, sizes=sizes,
                gains=gains[..., :goals], probe=gains[..., goals:],
                school=np.concatenate(school), sd=study.sd)


if __name__ == '__main__':
    work, suite, recipe, dims, *jobs = sys.argv[1:]
    for job in jobs:
        n, k = divmod(int(job), 1000)
        now = time.time()
        p = Panel(work, suite, n, k)
        arm = Study(p)
        for d in map(int, dims.split(',')):
            out = evaluate(arm, recipe, (d,)*3)
            np.savez(p.dest/f'{recipe}{d}.npz', **out)
            print(n, k, d, out['gains'].shape, round(time.time()-now, 2), flush=True)
