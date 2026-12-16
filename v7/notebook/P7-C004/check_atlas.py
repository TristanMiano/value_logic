"""Rebuild the five headline contrasts by direct indexing of scores."""
import numpy as np
import pandas as pd
from pathlib import Path
import sys


def five(ds):
    out = ds['gains']
    assert out.shape == (530, 3, 2, 108)
    tags = ds['tag']
    def single(tag, age=512, layer=2, slot=1):
        a = (tags == tag)&(ds['step'] == age)&(ds['layer'] == layer)
        assert a.sum() == 1
        return out[a, slot, 1, :96].astype(float).mean()
    def both(tag, *args):
        return .5*(single(tag, *args)+single('minus_'+tag, *args))
    rim = (both('corner')+both('border'))/2
    win = both('victory')
    return [rim-win, win-single('permuted'), single('joint')-win,
            single('now', -1, -1)-rim,
            both('victory', 2048, 0, 2)-both('victory', 2048, 2, 2)]


def verify(work):
    data = []
    for i in range(10, 34):
        config = []
        for n in (6, 8, 10):
            for d in (32, 128):
                with np.load(work/'basic'/str(n)/str(i)/f'atlas{d}.npz') as ds:
                    config.append(five(dict(ds)))
        data.append(np.mean(config, 0))
    reference = pd.read_csv(work/'tables/atlas_units.csv')
    np.testing.assert_allclose(data, reference.iloc[:, 1:].values, rtol=1.e-8)
    print('checked', len(data), 'rows')


if __name__ == '__main__':
    verify(Path(sys.argv[1]))
