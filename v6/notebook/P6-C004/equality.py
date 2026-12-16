"""On what can two role prices disagree beyond the signed score?"""
from atlas import *
from collections import defaultdict
import torch
from fit import SEEDS,load


def groups(g,v):
    keys=defaultdict(list)
    for j in g.test:
        keys[g.ply[j],round(v[j],10)].append(j)
    pairs=np.array([(i,j) for entry in keys.values() for i,j in combinations(entry,2)])
    i,j=pairs.T
    keep=abs(g.pair[i].sum(1)-g.pair[j].sum(1))>1e-8
    i,j=i[keep],j[keep]
    assert np.max(abs(v[i]-v[j]))<1.e-10
    return i,j


def effects(a,g,out,H,eq,one):
    z=g.test
    w,b,d=a.nominate(H)
    c=np.array([0,1])
    u=max((c,c[::-1]),key=lambda r:d[r,c].mean())
    pos=H[:,u]*w[u,c]+b[u,c]
    i,j=eq
    A=g.pair[j]-g.pair[i]
    B=pos[j]-pos[i]
    assert abs(A[:,0]-A[:,1]).max()<1e-9
    def agree(x,y):
        return ((x*y>0)+.5*(y==0)).mean()
    dy=A.sum(1)
    est=B.sum(1)
    r=dict(M=int(u[0]),R=int(u[1]),M_slope=w[u[0],0],R_slope=w[u[1],1],
           eq_r2=1-np.sum((dy-est)**2)/np.sum(dy**2),eq_sign=agree(dy,est),
           eq_M=agree(dy,B[:,0]),eq_R=agree(dy,B[:,1]),eq_both=((B*dy[:,None]>0).all(1)).mean(),
           error=abs((dy-est)/2).mean())
    # Give the scalar a fitted orientation for predicting the sum even within exact ties.
    buckets=defaultdict(list)
    for v in a.q:
        buckets[g.ply[v],round(g.score[v],10)].append(v)
    alpha=0
    for indices in buckets.values():
        y=g.pair[indices].sum(1)
        alpha+=(out[indices]-out[indices].mean())@y
    r['eq_scalar']=agree(dy,np.sign(alpha)*(out[j]-out[i]))
    # Cross-sensitivity on same-ply boards with apparently identical value for one side.
    for k,(i,j) in enumerate(one):
        x=pos[j]-pos[i]
        y=g.pair[j]-g.pair[i]
        r['fixed'+'MR'[k]]=np.mean(abs(x[:,k]))
        r['active'+'RM'[k]]=np.mean(abs(x[:,1-k]-y[:,1-k]))
        r['size'+'RM'[k]]=np.mean(abs(y[:,1-k]))
    return r


@torch.no_grad()
def study(src,dst):
    g=Game()
    a=Readings(g)
    eq=groups(g,g.score)
    one=[groups(g,g.pair[:,k]) for k in [0,1]]
    print('same score, M, R',*[len(i) for i,j in [eq,*one]])
    rows=[]
    for kind in ['free','split','two','last']:
        start=len(rows)
        for seed in SEEDS:
            net=load(src,kind,seed)
            p,h=net(torch.from_numpy(g.x))
            H=h[-1].numpy().astype(float)
            r=effects(a,g,p.numpy().astype(float),H,eq,one)
            rows.append(dict(model=kind,seed=seed,**r))
        cols=('eq_r2','eq_sign','eq_scalar','eq_both','fixedM','activeR','fixedR','activeM')
        print(kind,cols,np.round([np.mean([r[y] for r in rows[start:]]) for y in cols],4))
        print('signs',np.round([r['eq_sign'] for r in rows[start:]],3))
    tab(Path(dst)/'equal.csv',rows)


if __name__=='__main__':
    study(*sys.argv[1:])
