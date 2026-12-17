"""Train the strategic corner pair, with a signed copy and the full comparators.

Use the repair panel without changing its dimensions, randomization or optimizer.
Every modified target in this run occupies a new slot in the output files.
"""
from pathlib import Path
import sys,time
import numpy as np
from repair import (MOTIVES,PAIRS,FORMS,TERMS,targets,study,STEPS,fitness,evaluate,
                    START,RIVAL,TOTAL,path,user_data,save)

NEW=dict(mixed='corner',negated='copy_corner',fixed='uniform_corner')
TOPICS=tuple(NEW.get(k,k) for k in MOTIVES)
BOOK=tuple((form,NEW.get(name,name)) for form,name in TERMS)


def values(f,index,source):
    s,h,p=targets(f,index,source)
    z=f['v']
    p[PAIRS.index('mixed')]=h[:,:,6:8]
    p[PAIRS.index('negated')]=h[:,:,[6,6]]*np.array([1.,-1.])
    p[PAIRS.index('fixed')]=z[:,:,0,5,None]*np.array([1.,-1.])
    assert np.array_equal(h[:,:,6:8],z[:,:,3:5,5])
    return s,h,p


def run(work,n,i,role):
    before=time.perf_counter()
    folder=path(work,n,i)
    dest=folder/f'pawn_{role}.npz'
    if dest.exists():
        return
    t=user_data(work,n,i)['t']
    out={}
    with np.load(folder/'users.npz') as f:
        tags=values(f,i+889,'a')
    def build(which):
        return study(work,n,i,which,role=='b',labeler=values,built='rims',namespace=293050)
    left=dict(build('a'))
    for k,right in build(role):
        for area,q in [('usual',slice(START,RIVAL)),('further',slice(RIVAL,TOTAL))]:
            if (role!='b' or k!=max(STEPS)) and area=='further':
                continue
            data=evaluate(left[k],right,t,q,f'{area}_{k}_',role=='b')
            if role=='b':
                data[f'{area}_{k}_fitness']=(fitness(left[k][0],tags,q)+fitness(right[0],tags,q))*.5
            out.update(data)
    save(dest,out)
    print(n,i,role,round(time.perf_counter()-before,2),flush=True)


if __name__=='__main__':
    for x in map(int,sys.argv[3:]):
        run(Path(sys.argv[1]),8 if x<1000 else 12,x%1000,sys.argv[2])
