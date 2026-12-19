"""Development search for costly approval cycles in the P7-C005 evidence.
No fresh utility enters this search. Rows are teachers, columns are clients.
"""
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import linprog

IDS=np.array([j for j in range(72) if j%9 not in (6,8)])
TYPES=['win','count','lead_pair','corner_copy','random_corner','corner_pair','joint','many','shuffle']
FORMS=['standard','tactical','smooth','leaky','small','small_leaky','linear','small_linear']


def read(work,size,indices):
    def one(i):
        with np.load(work/'court'/str(size)/str(i)/'pawn_b.npz') as d:
            return d['usual_2048_job0'][-1].astype(float)
    return np.stack([one(j) for j in indices])


def archive(work):
    return np.stack([read(work,n,range(301,353)) for n in (8,12)])


def order(a,k=14):
    # x: games x cycles x 3 x clients
    return np.argsort(a,axis=-1)[...,-k:]


def marks(v,y):
    return (y-np.roll(y,1,axis=-2))@v


def best(v,support,quota=14,one=False,benefit=.34):
    # Each chosen coalition strictly prefers the new portfolio. Require the
    # average client at each proposed school to do at least this well.
    scenarios,m,n=v.shape
    dim=3*m+1
    c=np.zeros(dim)
    c[-1]=-1.
    eq=np.zeros((3,dim))
    limit=[]
    a=[]
    for j in range(3):
        eq[j,j*m:(j+1)*m]=1.
        for s in range(scenarios):
            row=np.zeros(dim)
            row[j*m:(j+1)*m]=-v[s].mean(1)
            a.append(row)
            limit.append(-benefit)
            for i in support[s,j]:
                z=np.zeros(dim)
                z[j*m:(j+1)*m]=-v[s,:,i]
                t=(j-1)%3
                z[t*m:(t+1)*m]=v[s,:,i]
                z[-1]=1.
                a.append(z)
                limit.append(0.)
    sol=linprog(c,np.array(a),np.array(limit),eq,np.ones(3),
              bounds=[(0.,1.)]*(3*m)+[(None,None)],method="highs")
    if not sol.success:raise ValueError(sol.message)
    x=sol.x[:-1].reshape(3,m)
    return -sol.fun,x


def generate(v,count,g):
    # Random allocations. Keep the most promising simultaneous triangles.
    x=g.dirichlet(np.full(v.shape[1],.07),size=(count,3))
    y=marks(v[:,None],x)
    score=np.partition(y,-14,axis=-1)[...,-14].min((0,2))
    return x[score.argsort()[::-1]],score.max()


def search(work,n,seed,cut=.34,ids=IDS):
    data=archive(work)[:,:,ids]
    v=data.mean(1)
    g=np.random.default_rng(seed)
    tries,value=generate(v,40000,g)
    print('initial',value,flush=True)
    history=[]
    top=0.
    for t in range(n):
        y=tries[t]
        if t>15:
            ranked=sorted(history,key=lambda a:-a[0])
            y=ranked[g.integers(min(20,t))][1]
            a=g.uniform(.01,.75)
            y=(1-a)*y+a*tries[g.integers(3000)]
        for _ in range(4):
            membership=order(marks(v,y))
            margin,y=best(v,membership,benefit=cut)
            if margin>top:
                top=margin
                print(t,round(top,5),np.round((y@v).mean(2),3).tolist(),flush=True)
                for row in y:
                    print('  ', [(int(ids[j]),round(float(row[j]),4))
                             for j in np.flatnonzero(row>1e-6)],flush=True)
        history.append((margin,y))
    full=np.zeros((3,72))
    full[:,ids]=max(history,key=lambda a:a[0])[1]
    return full


if __name__=='__main__':
    root=Path(sys.argv[1])
    eps=float(sys.argv[3])
    idx=IDS if len(sys.argv)==4 else np.array(list(map(int,sys.argv[4:])))
    x=search(root,120,3785,eps,idx)
    np.save(sys.argv[2],x)
