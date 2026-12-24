"""One intermediate wage. Run python middle.py DEST 4"""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys
import torch
import numpy as np
from scipy.stats import beta
import roles
import pre

N = 256
G = 32
P = pre.weigh(8, 1/256)


def run(start):
    torch.set_num_threads(1)
    keys = [([133477,i,0],[133477,i,1]) for i in range(start,start+G)]
    bids = []
    try:
        for wage in [.8, .2]:
            pre.OLD = roles.OLD = wage
            for q in (0,1):
                state,_,_ = pre.learner(keys, 8, 6, q, 1/256, (4096,))
                _,h,y = state[4096]
                opt = [roles.repfit(row,P,.4*q) for row in h[:,::7]]
                bids.append(np.stack((y[:,0], [z[0][0] for z in opt], [z[2] for z in opt])))
    finally:
        pre.OLD = roles.OLD = .8
    return np.stack(bids).reshape(2,2,3,G)


def main(dest,jobs):
    dest.mkdir(parents=True,exist_ok=True)
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        a = np.concatenate(list(pool.map(run,range(0,N,G))),axis=-1)
    assert a.shape == (2,2,3,N)
    roles.dump(dest/'middle.csv', 'unit,wage,bonus,raw,fit,h'.split(','),
               [[k,w,.4*q,*a[j,q,:,k]] for k in range(N)
                for j,w in enumerate([.8,.2]) for q in (0,1)])
    cols = []
    all_ok = {}
    for j,w in enumerate([.8,.2]):
        for m,method in enumerate(['raw','fit']):
            for cent in (False,True):
                y = a[j,:,m]
                if cent:
                    y = np.round(y,2)
                right = np.stack([y[0]<.2,y[1]>.2])
                pair = right.all(axis=0)
                all_ok[j,m,cent] = pair
                cols.append([w,method,int(cent),*right.sum(axis=1),pair.sum(),
                             *(y==.2).sum(axis=1)])
    roles.dump(dest/'compare.csv','wage,method,cent,right0,right4,both,tie0,tie4'.split(','),cols)
    high,mid = (all_ok[j,0,False] for j in (0,1))
    assert all_ok[1,1,False].all()
    tests = []
    for title,mask,margin in [('middle',mid,.8), ('win',mid & ~high,.15),
                              ('lost_precision',~all_ok[1,1,True],.05),
                              ('reverse',high & ~mid,None)]:
        s = int(mask.sum())
        p = .05/6
        l = beta.ppf(p,s,N-s+1) if s else 0
        u = beta.isf(p,s+1,N-s) if s<N else 1
        tests.append([title,s,s/N,l,u,margin,int(l>margin) if margin is not None else None])
    roles.dump(dest/'middle_tests.csv','rule n estimate lower upper margin pass'.split(),tests)
    print(*cols,*tests,sep='\n')


if __name__ == '__main__':
    main(Path(sys.argv[1]),int(sys.argv[2]))
