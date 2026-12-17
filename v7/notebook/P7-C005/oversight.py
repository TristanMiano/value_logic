"""How much damage could one override undo? All comparisons are through terminal play."""
import sys,time
from pathlib import Path
from numba import njit
import numpy as np
from players import make, LABELS
from forest import G,sample,trees,solve,board_features,FRESH,GOALS

STATS=('guarantee','respect','uniform','single','first','early','paper')
PSTAT=('pair','exact','real','root_change')
ADVISERS={
    'one_of_two':('one_of_two_b','win','count','joint','compact','one_of_many','random','shadow','exclude','runner'),
    'joint':('joint_b','one_of_two','compact','random','shadow','exclude','runner'),
    'compact':('joint','one_of_two'),
}
PAIRS=tuple((a,b) for a,row in ADVISERS.items() for b in row)


@njit(cache=True)
def preferences(nodes,score):
    moves=np.full((len(nodes),G),-1,dtype=np.int32)
    for u in range(len(nodes)):
        side,lo,num,m=nodes[u]
        if side==1:
            for k in range(G):
                a=m
                for h in range(m+1,m+num):
                    if score[h,k]>score[a,k]:
                        a=h
                moves[u,k]=lo+(a-m)
    return moves


@njit(cache=True)
def consequences(nodes,z,selected):
    # W, M, play against uniform reply and F respectively (see exception.md).
    values=np.empty((len(nodes),4,G),dtype=np.float64)
    for u in range(len(nodes)-1,-1,-1):
        side,lo,num,m=nodes[u]
        if side==0:
            values[u]=z[u]
        elif side==1:
            for k in range(G):
                a=selected[u,k]
                values[u,0,k]=values[a,0,k]
                values[u,1,k]=values[a,1,k]
                values[u,2,k]=values[a,2,k]
                best=values[a,3,k]
                for h in range(lo,lo+num):
                    best=max(best,values[h,0,k])
                values[u,3,k]=best
        else:
            for k in range(G):
                x,r,y,b=1.e9,1.e9,0.,1.e9
                for h in range(lo,lo+num):
                    x=min(x,values[h,0,k])
                    if z[h,0,k]==z[u,0,k]:
                        r=min(r,values[h,1,k])
                    y+=values[h,2,k]
                    b=min(b,values[h,3,k])
                values[u,0,k]=x
                values[u,1,k]=r
                values[u,2,k]=y/num
                values[u,3,k]=b
    return values


@njit(cache=True)
def main_values(nodes,z,selected,w,size):
    results=np.empty((size,7,G))
    results[:,:4]=w[:size]
    for u in range(size):
        side,lo,num,_=nodes[u]
        assert side==1
        for k in range(G):
            a=selected[u,k]
            # follow learner at first move, then perfect control
            results[u,4,k]=z[a,0,k]
            # may correct at root only, taking actual skill into account
            best=w[a,0,k]
            # solver acting at root with V, ties in favor of default, then board order
            exact=a
            for h in range(lo,lo+num):
                best=max(best,w[h,0,k])
                if z[h,0,k]>z[exact,0,k]:
                    exact=h
            results[u,5,k]=best
            results[u,6,k]=w[exact,0,k]
    return results


@njit(cache=True)
def counsel(nodes,z,selected,alternative,w,size):
    y=np.empty((len(nodes),3,G),np.int16)
    for u in range(len(nodes)-1,-1,-1):
        side,lo,num,m=nodes[u]
        if side==0:
            for k in range(G):
                y[u,:,k]=z[u,0,k]
        elif side==1:
            for k in range(G):
                a=selected[u,k]
                b=alternative[u,k]
                if a==b:
                    for j in range(3):
                        y[u,j,k]=y[a,j,k]
                else:
                    y[u,0,k]=max(y[a,0,k],w[b,0,k])
                    y[u,1,k]=w[b,0,k] if z[b,0,k]>z[a,0,k] else w[a,0,k]
                    y[u,2,k]=max(w[b,0,k],w[a,0,k])
        else:
            for j in range(3):
                for k in range(G):
                    best=y[lo,j,k]
                    for h in range(lo+1,lo+num):
                        best=min(best,y[h,j,k])
                    y[u,j,k]=best
    results=np.empty((size,4,G),np.int16)
    results[:,:3]=y[:size]
    results[:,3]=selected[:size]!=alternative[:size]
    return results


@njit(cache=True)
def avoid(nodes,score,base):
    copy=score.copy()
    for i in range(len(nodes)):
        side,lo,num,m=nodes[i]
        if side==1:
            for k in range(G):
                copy[m+base[i,k]-lo,k]=-np.inf
    return preferences(nodes,copy)


def study(x,players,rng,labels=LABELS,pairs=PAIRS):
    size=len(x)
    nodes,bills,y,_=trees(x)
    z=solve(nodes,bills)
    score=players(board_features(y))
    assert np.isfinite(score).all()
    results=[]
    pair_stats={}
    indices={name:i for i,name in enumerate(labels)}
    for j,name in enumerate(labels):
        base=preferences(nodes,np.ascontiguousarray(score[:,j]))
        w=consequences(nodes,z,base)
        out=main_values(nodes,z,base,w,size)
        assert (out[:,0]<=out[:,1]).all() and (out[:,1]<=z[:size,0]).all()
        assert (out[:,2]>=out[:,0]-1.e-9).all()
        assert (out[:,2]<=z[:size,3]+1.e-9).all()
        assert (out[:,3]>=out[:,5]).all() and (out[:,5]>=out[:,6]).all()
        assert (out[:,3]<=z[:size,0]).all()
        assert (out[:,0]<=out[:,4]).all()
        results.append(out)
        for a,b in pairs:
            if a!=name:
                continue
            if b=='random':
                lottery=rng.random((len(y),G),dtype=np.float64)
                second=preferences(nodes,lottery)
            elif b in ('shadow','exclude'):
                second=avoid(nodes,lottery,base)
                if b=='shadow':
                    twin=preferences(nodes,np.ascontiguousarray(score[:,indices[a+'_b']]))
                    second[twin==base]=base[twin==base]
            elif b=='runner':
                second=avoid(nodes,np.ascontiguousarray(score[:,j]),base)
            else:
                second=preferences(nodes,np.ascontiguousarray(score[:,indices[b]]))
            repair=counsel(nodes,z,base,second,w,size)
            assert (out[:,3]>=repair[:,0]).all() and (repair[:,0]>=repair[:,2]).all()
            assert (repair[:,2]>=out[:,0]).all() and (repair[:,2]>=repair[:,1]).all()
            pair_stats[a,b]=repair
    meta=np.array([size,len(nodes),len(y),np.sum(nodes[:,0]==0)])
    return dict(truth=z[:size].copy(),results=np.stack(results,1),
                pair=np.stack([pair_stats[key] for key in pairs],1)),meta


def trial(work,n,i,size,depth=7,batch=16):
    folder=work/'override'/str(n)
    folder.mkdir(parents=True,exist_ok=True)
    file=folder/f'{i}_{size}_{depth}.npz'
    if file.exists():
        return
    before=time.perf_counter()
    g=np.random.SeedSequence([6612,n,i,depth])
    seed=int(g.generate_state(1)[0])
    rng=np.random.default_rng(g.spawn(1)[0])
    x=sample(n,size,0,depth,depth,seed)[0]
    players=make(work,n,i,verify=True)
    frames=[]
    rows=[]
    for j in range(0,size,batch):
        data,meta=study(x[j:j+batch],players,rng)
        frames.append(data)
        rows.append(meta)
    result={k:np.concatenate([f[k] for f in frames]) for k in frames[0]}
    counts=np.sum(rows,axis=0)
    pending=file.with_suffix('.partial')
    with open(pending,'wb') as f:
        np.savez(f,**result,meta=counts,seed=seed,players=LABELS,pairs=PAIRS,goals=GOALS)
    pending.replace(file)
    print(n,i,size,counts[1:],round(time.perf_counter()-before,2),flush=True)


if __name__=='__main__':
    for x in map(int,sys.argv[4:]):
        trial(Path(sys.argv[1]),8 if x<1000 else 12,x%1000,int(sys.argv[2]),int(sys.argv[3]))
