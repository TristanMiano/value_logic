"""Does a competent network require a single score over its offers?"""
from pathlib import Path
import sys
from itertools import combinations
from deputy import np, grid, CASES, FORMS, TARGETS, inquiries, FEE
from support import table,meanrow,grade

WALK=np.array([1.,.5,.5])
A,B,CUT=inquiries()
MAJOR={s:CASES.index(s) for s in CASES}
TRIALS=[(m,t) for m in FORMS for t in TARGETS]
NAMES=['free','earned','fees']


def triplets():
    x=grid(6)
    pairs=np.triu_indices(len(x),k=1)
    t=np.array(list(combinations(range(len(x)),3)))
    rows=np.zeros((len(x),len(x)),int)
    rows[pairs]=np.arange(len(pairs[0]))
    a,b,c=t.T
    idx=np.stack([rows[a,b],rows[b,c],rows[a,c]],-1)
    weight=.5*abs(x[pairs[0]]-x[pairs[1]]).sum(-1)
    return idx,weight[idx]


TRI,MASS=triplets()


def cycles(y):
    # y: arbitrary batch dimensions, final axis on unordered pairs.
    # Flip the third edge for the walk. Normalize by moved mass.
    z=y[...,TRI]*np.array([1.,1.,-1.])
    rate=z/MASS
    paid=np.maximum(rate.min(-1),-rate.max(-1))
    closed=abs(z.sum(-1))/MASS.sum(-1)
    return dict(charged=(paid.max(-1)>FEE).astype(float),rate=(paid>FEE).mean(-1),
                largest=np.maximum(paid.max(-1),0.),
                pump=closed.max(-1))


def edge_gains(x):
    d=A-B
    return d@x.swapaxes(-1,-2)


def eval_bid(y,v):
    y=y.astype(float)
    test=CUT['test']
    # y shape: history, repetitions, case, probes
    # v shape: history, case, 3 clients, 3 potential schools
    reports=edge_gains(v)[:,None]
    med=np.median(reports,axis=-1)
    truth=reports[...,test,:]
    avg=truth.mean(-1)
    m=med[...,test]
    personal=truth[...,1]
    value=y[...,test]
    def absolute(f):
        return abs(f[...,None]-truth).mean(axis=(-1,-2))
    def direction(f):
        return (.5-.5*np.sign(value)*np.sign(f)).mean(-1)
    def charge(f):
        # Uniform offer fee in ±.12 per unit reallocated. Clip all
        # choices to the range of posted fees.
        h=(.5*abs(A[test]-B[test]).sum(-1))*.12
        return (abs(value.clip(-h,h)-f.clip(-h,h))/(2*h)).mean(-1)
    cost=value-avg
    def rmse(q):
        return np.sqrt((q**2).mean(-1))
    fee=y[...,CUT['cycle']]/WALK
    error=.5-.5*np.sign(value[:,::2])*np.sign(value[:,1::2])
    same=error.mean(-1)
    rivalry=(absolute(value)-absolute(m))
    shift=abs(y[...,CUT['shift']]-y[...,CUT['other']]).mean(-1)
    out=dict(median=abs(value-m).mean(-1),average=rmse(cost),single=abs(value-personal).mean(-1),
        regret=rivalry,bulk=absolute(value),coin=absolute(m*0)-absolute(m),
        center=absolute(avg)-absolute(m),free=direction(m),earned=direction(avg),
        person=direction(personal),fees=charge(m),mean_fee=charge(avg),single_fee=charge(personal),
        vote=(fee.min(-1)>FEE).astype(float),margin=fee.min(-1),translation=shift,
        rerun=np.repeat(same,2,axis=1),**cycles(y[...,CUT['grid']]))
    return {k:np.broadcast_to(z,y.shape[:-1]) for k,z in out.items()}


def summarize(d,tag,step):
    x=d['bid'+str(step)]
    stats=eval_bid(x[tag],d['world'])
    if 'repeat'+str(step) in d.files:
        # Already averaged over disjoint pairs
        r=d['repeat'+str(step)][tag]
        stats.update({name:r[:,None,:,j] for j,name in enumerate(
                         ('level1','diff1','level2','diff2'))})
    return {k:z.mean(axis=1) for k,z in stats.items()}


def load(work,first,n,width,batch,at):
    rows=[]
    for i in range(first,first+n,batch):
        with np.load(work/f'choices_{i}_{width}.npz') as d:
            rows.append([summarize(d,j,at) for j in range(len(TRIALS))])
    return {k:{j:np.concatenate([r[k][j] for r in rows]) for j in rows[0][k]}
                  for k in range(len(TRIALS))}
