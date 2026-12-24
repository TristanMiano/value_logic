"""Retrospective diagnostics on the two seen panels. Run python spread.py DEST [jobs]."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys
import torch
import numpy as np
import echo as a
import learner as b
import trial

N = a.N


def gap(delta):
    n = delta.shape[-1]
    return (np.sort(delta,axis=-1)@(np.arange(n)*2-n+1))/(n*(n-1))


def compute(p,law,z):
    # p=class labels, law=actual truth, z=two observed lists
    g,ix,n = np.unique(p,return_inverse=True,return_counts=True)
    assert len(law)==len(p)==N
    mean = np.stack([np.bincount(ix,s)/n for s in z])[:,ix]
    worst = np.zeros(2)
    delta = z[0]-z[1]
    inside = 0.
    pairs = 0
    for c in np.flatnonzero(n>=2):
        f = ix==c
        assert np.ptp(law[f])==0
        worst = np.maximum(worst,np.ptp(z[:,f],axis=1))
        share = n[c]*(n[c]-1)/(N*(N-1))
        inside += share*gap(delta[f])
        pairs += share
    loss = .5*np.var(z-law,axis=1,ddof=1)
    removed = .5*np.var(z-mean,axis=1,ddof=1)
    left = .5*np.var(mean-law,axis=1,ddof=1)
    np.testing.assert_allclose(loss,left+removed,atol=1e-10,rtol=0.)
    D = gap(delta)
    after = gap(mean[0]-mean[1])
    assert D+1e-12>=after
    return np.array([D,inside,pairs,after,loss[0],loss[1],removed.mean(),
                     left.mean(),worst.mean(),(worst>.1).mean(),(worst>.5).mean()])


def quote(key):
    first,width = key
    ids = list(range(first,first+b.GROUP))
    labels = []
    for j in ids:
        rng = np.random.default_rng([140102,j])
        tapes = [trial.tape(rng,N,5) for _ in range(2)]
        labels.append([trial.network(N,tapes,age,1.)[1] for age in b.AGES])
    values = np.stack([b.histories(j)[0] for j in ids])
    net = b.parameters(ids,width)
    opt = torch.optim.Adam(net,lr=.01)
    ret = []
    for stage,age in enumerate(b.AGES):
        idx = b.records(ids,stage)
        v = values[:,stage]
        pred = b.fit(net,opt,idx,v.reshape(-1,N))
        p = pred[:,-1].reshape(len(ids),2,5,N)
        ret.append([compute(labels[j][stage],v[j,0,0],p[j,0,[0,2]]) for j in range(len(ids))])
    return np.stack(ret,axis=1)


def memory(key):
    first,width = key
    keep = {}
    old = a.stats
    def log(net,items,law):
        bid = a.read(net,items)[0]
        delta = bid[:,0]-bid[:,1]
        ok = ((np.arange(N)[None,:]!=items[:,:1])&(np.arange(N)[None,:]!=items[:,1:]))
        excess = delta[ok].reshape(len(items),N-2)
        outside = gap(excess)*(N-2)*(N-3)/(N*(N-1))
        all_pairs = gap(delta)
        v = old(net,items,law)
        std = np.std(excess,axis=1,ddof=1)
        keep[len(keep)] = np.stack([all_pairs,outside,v[:,0],std],axis=1)
        return v
    a.stats = log
    try:
        x,_ = a.run(key)
    finally:
        a.stats = old
    out = np.stack(list(keep.values()),axis=1)
    np.testing.assert_allclose(x[:,:,a.MET.index('history_diverge')],out[:,:,0],atol=1e-10)
    return out


def save(path,fn,m,name,keys,label,readback,jobs):
    import csv
    n = len(keys)
    task = [(i,w) for i in range(0,m.J,m.GROUP) for w in m.WIDTHS]
    y = list(jobs.map(fn,task))
    x = np.stack(y).reshape((m.J//m.GROUP,len(m.WIDTHS),m.GROUP,n,-1))
    mu = x.mean(axis=(0,2))
    rows = []
    with open(Path(__file__).parent/label,encoding='utf8') as f:
        old = list(csv.DictReader(f))
    for i,w in enumerate(m.WIDTHS):
        for j,k in enumerate(keys):
            data = mu[i,j]
            readback(old,data,w,k)
            rows.append([w,k,*data])
    trial.write(path,['width','time',*name.split()],rows)
    print(path,len(rows))


def quotecheck(old,data,w,k):
    x = {s['buyer']:s for s in old if s['rule']==str(w) and float(s['cost'])==0.
        and abs(float(s['age'])-k)<1e-7 and int(s['step'])==512}
    other = x['shared same']
    for v,before in zip(data[[0,4,5]],[other['disagree'],x['first']['loss'],other['loss']]):
        assert abs(v-float(before))<1e-7,(v,before)


def memcheck(old,data,w,k):
    u, = [s for s in old if int(s['width'])==w and int(s['step'])==k]
    assert abs(float(u['history_diverge'])-data[0])<1e-7
    assert abs(float(u['loss'])-data[2])<1e-7


def main(path,jobs):
    path.mkdir(parents=True,exist_ok=True)
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        save(path/'quotation.csv',quote,b,
             'different within pair_share pooled first_loss other_loss removed left worst over01 over05',
             b.AGES,'learnt/mean.csv',quotecheck,pool)
        save(path/'spread.csv',memory,a,'history outside loss std',a.CLOCK,
             'echoes/period.csv',memcheck,pool)


if __name__=='__main__':
    main(Path(sys.argv[1]),int(sys.argv[2]))
