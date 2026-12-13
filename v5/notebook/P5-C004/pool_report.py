"""Summarize the exploratory width check and preregistered finite portfolio."""
from pathlib import Path
from argparse import ArgumentParser
import numpy as np
from firm_report import interval


def collect(work, dest):
    out = {}
    for label, ids in [('pool', range(40,56)), ('width_', range(16))]:
        data = [np.load(work / f'{label}{i}.npz', allow_pickle=False) for i in ids]
        for k in data[0].files:
            out[label+k] = np.stack([z[k] for z in data])
    np.savez_compressed(dest, **out)


def report(path):
    z = np.load(path, allow_pickle=False)
    score = z['width_score']
    print('width data. Rows from one to six bits')
    gain = 1 - score[..., 1, :, 0]/score[..., 1, :, 1]
    print("arms", z['width_arms'][0])
    print('tasks: all and west')
    print(np.round(gain.mean(0)[..., 0], 6))
    print(np.round(gain.mean(0)[..., 1], 6))
    for j in range(6):
        print(j+1, 'broad gain margin over 18-bit ledger', interval(gain[:, j, 0, 0]-(j+1)/18),
              'uniform', interval(gain[:, j, 1, 0]-(j+1)/18))
    print("pool constant", z["poolbracket"][0])
    for j, v in enumerate(['no-file loss', 'verdict entropy', 'verdict net', 'index net']):
        a = z['poolrate'][:, j]
        print(v, interval(a), 'range', a.min(),a.max())
    methods = z['poolarms'][0]
    metrics = list(z['poolmetrics'][0])
    rows = z['pooldata']
    for j, method in enumerate(methods):
        print(method)
        for col, v in enumerate(metrics):
            if col > 8:
                continue
            a = rows[:, j, col]
            print(v, interval(a), 'range', round(a.min(),7), round(a.max(),7))
        print('net > 0 when full ledger and exact board lose',
              np.sum((z['poolrate'][:, 2:].max(1) < 0) & (rows[:, j, 8] > 0)))
    for j, a in [(1, 0), (2, 0), (2, 1)]:
        for col in [0, 7, 8]:
            print(methods[j], 'less', methods[a], metrics[col], interval(rows[:, j, col]-rows[:, a, col]))
    print("uniform net", rows[:, 0, 7])
    print('direct answer fee', interval(z['poolrate'][:, 0]-rows[:, 0, 7]))


if __name__ == '__main__':
    p = ArgumentParser()
    p.add_argument('file', nargs='?', type=Path, default=Path(__file__).with_name("pool.npz"))
    p.add_argument('--work', type=Path)
    args = p.parse_args()
    if args.work:
        collect(args.work, args.file)
    report(args.file)
