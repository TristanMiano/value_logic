"""Matched supervision interventions on the same paired schools."""
from pathlib import Path
import sys
import numpy as np
import time
import council as group
from council import torch, REG, pack, moments, cka, compare, kernel, ridge, earn, STUDY
from prizes import BASIS

MASKS = {
    'without_balance': [j for j in range(32) if j!=27],
    'no_counts': [j for j in range(32) if j not in (22,27)],
    'no_now': range(22),
    'now': range(22,32),
    'gap_only': [22,27],
    'space_only': [26,28,31],
    'except_counts_now': [j for j in range(22,32) if j not in (22,27)],
    'end': range(15),
    'history': range(15,22),
    'joint': range(32)
}
NAMES = (*MASKS,'untrained')
KEYS = ('board','move','action','earn','to_joint','to_counts','return')
assert BASIS[27]=='balance' and BASIS[22]=='immediate'
assert [BASIS[j] for j in MASKS['space_only']]==['perimeter','security','distance']


def cross(h,i):
    return tuple(x[i:i+1].expand_as(x) for x in h)


def score(a,b,m,y):
    p,q = [kernel(pack(t,m)) for t in (a,b)]
    out = []
    for reg in REG:
        z = [ridge(x[2][:,:STUDY],y[:STUDY],x[2][:,STUDY:],reg*m) for x in (p,q)]
        gain = torch.stack([earn(x,y[STUDY:]).mean(1) for x in z])
        point = gain.mean((0,2))
        same = compare(*z).mean((1,2))
        def alt(i):
            return .5*(cka(p[1],cross(q[1],i))+cka(cross(p[1],i),q[1]))
        tail = gain.mean(0).unflatten(1,(8,12)).mean(2)
        value = torch.stack([cka(p[0],q[0]),cka(p[1],q[1]),same,point,
                             alt(9),alt(4),gain.mean(2).diff(dim=0).abs()[0]],1)
        out.append(torch.cat((value,tail),1).cpu().numpy())
    return np.stack(out)


def run(work,n,k):
    masks = np.zeros((group.T,32))
    for row,ix in zip(masks,MASKS.values()):
        row[list(ix)] = 1.
    train,exam,y = group.sample(work,n,k)
    seeds = np.random.SeedSequence([71700,n,k]).generate_state(2)
    a,b = [group.collect(h,exam,{},seed,masks=masks) for h,seed in zip(train,seeds)]
    own = np.stack([[score(u,v,m,y) for m in group.RUNS] for u,v in zip(a,b)])
    path = work/'paired'/str(n)/str(k)
    orig = np.load(path/'council.npz')['grade']
    # Same RNG, kernel, tensor shapes and gradients on the unchanged tasks.
    for j in (9,10):
        np.testing.assert_allclose(own[:,:,:,j,:4],orig[:,:,:,0,j,:4],rtol=1.e-5,atol=1.e-5)
    np.savez(path/'unpack.npz',data=own)


if __name__=='__main__':
    work,*jobs = sys.argv[1:]
    for case in map(int,jobs):
        mark = time.time()
        run(Path(work),case//1000,case%1000)
        print(case,round(time.time()-mark,2),flush=True)
