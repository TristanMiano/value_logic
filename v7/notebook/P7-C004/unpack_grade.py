"""Which components support the reproducible lesson?"""
import sys
from pathlib import Path
import numpy as np
from unpack import KEYS, NAMES, REG
from council import RUNS
from prizes import FAMILIES
from summary import table, interval


def summary(work):
    rows = []
    for n in (8,12):
        g = np.stack([np.load(work/'paired'/str(n)/str(k)/'unpack.npz')['data']
                      for k in range(72,120)]).astype(float)
        for l in range(3):
            for ix,m in enumerate(RUNS):
                for j,reg in enumerate(REG):
                    for tag,name in enumerate(NAMES):
                        d = g[:,l,ix,j,tag]
                        a = g[:,l,ix,j,9]
                        vals = d.mean(0)
                        passes = ((d[:,0]>=.75)&(d[:,1]>=.75)&(d[:,2]>=.80)).sum()
                        detail = dict(zip((*KEYS,*FAMILIES[:8]),vals))
                        answer = interval(d[:,2]-a[:,2])
                        rows.append(dict(size=n, variant=name, layer=l+1, runs=m, reg=reg,
                                         passes=passes, **detail, agree_low=answer['lower'],
                                         agree_gap=answer['mean'],agree_high=answer['upper'],
                                         **interval(d[:,3]-a[:,3])))
    table(work,'rewards_removed',rows)


if __name__=='__main__':
    summary(Path(sys.argv[1]))
