"""Represent each historical school with recalculated pretraining on symmetric motifs."""
from pathlib import Path
import numpy as np
from curriculum import train, teach, local, difference


def catalog(work, job):
    code, k = divmod(int(job), 1000)
    n = code if code < 20 else code-20
    suite = 'basic' if code < 20 else 'paired'
    dest = Path(work)/suite/str(n)/str(k)
    if suite == 'basic':
        with np.load(dest/'lessons.npz') as p:
            ya, ba = p['teachy'], p['teachb']
            # Use 256 reader boards and 2,048 price boards for outer training.
            y = np.concatenate((p['studenty'][:256], p['pricey']))
            cost = np.concatenate((p['goals'][:256], p['goals'][2304:4352]))
            b = np.concatenate((p['studentb'][:256], p['priceb']))
        with np.load(Path(work)/'second'/str(n)/str(k)/'rep.npz') as p:
            yb, bb = p['y'], p['b']
    else:
        with np.load(dest/'sample.npz') as p:
            ya, yb, ba, bb, y, b, cost = [p[tag] for tag in ('ya','yb','ba','bb','y','b','price')]
    a, scales = train(ya, ba)
    bmap, _ = train(yb, bb, common=scales)
    x = difference(local(y))
    np.savez(dest/'linear.npz', a=a, b=bmap, scale=scales,
             signal=teach(x, a), repeat=teach(x, bmap),
             target=difference(cost), physical=(difference(b)/scales).astype(np.float32))


if __name__ == '__main__':
    import sys
    work, *keys = sys.argv[1:]
    for job in keys:
        catalog(work, job)
