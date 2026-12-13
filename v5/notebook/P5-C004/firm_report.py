"""Aggregate public-case evidence, excluding private per-position files."""
from pathlib import Path
from argparse import ArgumentParser
import numpy as np
from scipy.stats import t


def collect(work, dest, bits=6, ids=range(16)):
    records = []
    for i in ids:
        with np.load(work / f'firm_{bits}_{i}.npz', allow_pickle=False) as z:
            assert z['codes'].max() < (1 << bits)
            records.append({k: z[k] for k in z.files if k != 'codes'})
    assert all(np.array_equal(r['names'], records[0]['names']) and
               np.array_equal(r['groups'], records[0]['groups']) for r in records)
    stacked = {k: np.stack([r[k] for r in records]) for k in records[0]}
    assert np.isfinite(stacked['loss']).all()
    assert np.max(np.ptp(stacked['loss'][:, :, :, 1], axis=1)) < 1e-10
    assert np.allclose(stacked['loss'][..., 0], stacked['loss'][..., 2:4].sum(-1))
    np.savez_compressed(dest, **stacked, bits=bits, ids=np.array(list(ids)))


def interval(x):
    n = len(x)
    mid = np.mean(x)
    l = np.std(x, ddof=1) * t.ppf(.975, n-1) / np.sqrt(n)
    return '%.6f [%.6f, %.6f], %s/%s positive' % (mid, mid-l, mid+l, sum(x > 0), n)


def records(path):
    z = np.load(path, allow_pickle=False)
    methods, targets = list(z['names'][0]), list(z['groups'][0])
    a = z['loss']
    cols = z['selected']
    sel = a[np.arange(len(a)), cols]
    out = {m: {key: a[:, j, i] for i, key in enumerate(targets)}
           for j, m in enumerate(methods)}
    out['chosen'] = {key: sel[:, i] for i, key in enumerate(targets)}
    return z, out


def report(path):
    z, loss = records(path)
    def p(arm, goal):
        x = loss[arm][goal]
        return (x[:, 1]-x[:, 0])/x[:, 1]
    def old(arm):
        return p(arm, 'old')
    targets = 'old opponent new both both_west both_mid both_east cell cell_west cell_east win safe'.split()
    print("METHOD", *targets)
    for arm in loss:
        print(arm, *(f"{p(arm, g).mean():.5f}" for g in targets))
    print("Deployment loss, base loss, fees, wrong, fraction checked")
    for arm in loss:
        print(arm, *(f"{v:.6f}" for v in loss[arm]['old'].mean(0)))
    print("Breadth vs volume")
    for key in ['both_west', 'both_east', 'cell_west', 'cell_east', 'old', 'both', 'uci']:
        expand = p('broad', key)-p('west', key)
        volume = p('volume', key)-p('west', key)
        print(key, 'expand', interval(expand), 'volume', interval(volume))
        if key == 'both_east':
            print("expand - twice volume", interval(expand-2*volume),
                  "expand + twice volume", interval(expand+2*volume))
    print('Comparison with broad on uniform old goals. Positive favors broad.')
    for name in loss:
        if name != 'broad':
            print("vs", name, interval(old('broad')-old(name)))
    print("broad - 1/3", interval(old('broad')-1/3))
    print("additional observations")
    for target in ["new", "opponent", "both", "uci"]:
        print(target, "levels - broad", interval(p('levels', target)-p('broad', target)))
    print("chosen", list(z["names"][0][z["selected"]]))
    print("occupancy", z["occupancy"].mean(0))
    for arm in ("broad", "chosen", "levels", "occupancy", "joint_tree"):
        x = loss[arm]["old"]
        print(arm, "old raw gain", interval(x[:, 1]-x[:, 0]),
              "price over solver", interval(x[:, 0]/(18-int(z['bits']))),
              "price under baseline", interval((x[:, 1]-x[:, 0])/int(z['bits'])))
        print(arm, "uci", interval(p(arm, "uci")))


if __name__ == "__main__":
    p = ArgumentParser()
    p.add_argument("file", type=Path, nargs="?", default=Path(__file__).with_name("board.npz"))
    p.add_argument("--work", type=Path)
    a = p.parse_args()
    if a.work:
        collect(a.work, a.file)
    report(a.file)
