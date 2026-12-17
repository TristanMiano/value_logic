"""Aggregate over opportunities for entry within each pair of worlds."""
from pathlib import Path
import numpy as np
from establish import INTRO,RIVAL,COLD,ROUNDS,HOLD,NAMES
from summary import table,interval,contrasts


def evaluate(work,ids):
    data = []
    for k in ids:
        with np.load(work/'introduce'/f'{k}.npz') as z:
            data.append(dict(z))
    choice,first,second = (np.stack([z[key] for z in data])
                           for key in ('choice','first','second'))
    count = len(data)
    assert first.shape==(count,8,len(INTRO),4,4)
    assert second.shape==(count,8,len(RIVAL),4,4)
    assert choice.shape==(count,len(COLD),4,len(NAMES))
    final = choice[:,:,-1,NAMES.index('flip')]
    def pair(x):
        return x[:,:,:,-1,0].mean(1)
    tests = []
    for measure, key, group in [
        (final,COLD,[('unlocked','ordinary',.30),('aligned','rotated',.25),
                     ('latent','ordinary',.03),('early','isolate',.18),('returned','ordinary',.25)]),
        (pair(first),INTRO,[('import','mutant',.04),('foreign','opaque',.02),
                            ('perfect','mutant',.10),('import','shortcut',.04)]),
        (pair(second),RIVAL,[('direct_cheaper','direct',.35)])]:
        for pos,neg,margin in group:
            tests.append((pos+'_'+neg,measure[:,key.index(pos)]-measure[:,key.index(neg)],'>',margin))
    rows,stats = [],[]
    for i,key in enumerate(COLD):
        for j,d in enumerate(HOLD):
            raw = choice[:,i,j]
            p = raw[:,NAMES.index('flip')]
            rows.append(dict(start=key,day=d,above=(p>.50).mean(),
                             **dict(zip(NAMES,raw.mean(0))),**interval(p)))
    for name,entry,group in [('separate',first,INTRO),('reversible',second,RIVAL)]:
        for i,key in enumerate(group):
            for j,d in enumerate(ROUNDS[1:]):
                a = entry[:,:,i,j]
                p = a[:,:,0]
                stats.append(dict(incumbent=name,entrant=key,day=d,
                                  absent=(p==0).mean(),over_half=(p>.5).mean(),all=(p==1).mean(),
                                  general=a[:,:,2].mean(),flip=a[:,:,1].mean(),**interval(p.mean(1))))
    contrasts(work,'origins',tests,True)
    table(work,'founders',rows)
    table(work,'entry',stats)


if __name__=='__main__':
    import sys
    evaluate(Path(sys.argv[1]),range(100,196))
