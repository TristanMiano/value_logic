"""Everybody sees the draw at once, after exactly h turns including passes."""
import sys,time
from pathlib import Path
from numba import njit
import numpy as np
from forest import sample, GOALS, FRESH, G, board_features, trees
from players import make
from lottery import decks

PRIORS=('margin','victory','old','fresh')
C=len(PRIORS)
SKILLS=(.125,.5,1.)
DELAYS=(1,2,3,4,5,6)
SCHOOL=('win','negated','count','one_of_two','joint','compact','one_of_many','raw')
STRATEGIES=('random','prior','victory','old','instant','derivative','count_exact','up',
            'down','tactical','current',*SCHOOL,'many_fresh','joint_fresh','compact_fresh','history_now','history_plan','fresh_plan')
# "prior" uses the +/- margin prior, optimizing for exactly this delay.
# "current" acts as if the true lottery were announced after one move.
P=len(STRATEGIES)


def priors(n):
    units=np.array([1,n*n,4*(n-1),4,2*n*(n-1),n*n/4,1,1,n*n+4*n,n*n+n,1.])
    masks=np.zeros((len(units),C))
    masks[1,0]=1
    masks[0,1]=1
    masks[2:6,2]=1
    masks[6:,3]=1
    weights=masks/(masks.sum(0)[None]*units[:,None]*2)
    assert G==len(units)*2 and GOALS[2]=='margin_up'
    return np.repeat(weights,2,axis=0)


@njit(cache=True)
def known(nodes,y,q):
    z=np.empty((len(nodes),G))
    for u in range(len(nodes)-1,-1,-1):
        side,lo,count,m=nodes[u]
        if side==0:
            z[u]=y[u]
        else:
            for j in range(G):
                r=z[lo,j]
                t=0.
                for h in range(lo,lo+count):
                    v=z[h,j]
                    t+=v
                    if side*(v-r)>0:
                        r=v
                z[u,j]=(1-q)*t/count+q*r
    return z


@njit(cache=True)
def derivative(nodes,z,turns,size,horizon):
    # Mass of each prefix under uniform play, then future control credits per turn.
    credit=np.zeros((size,horizon,G//2))
    freq=np.zeros(len(nodes))
    root=np.arange(len(nodes))
    freq[:size]=1.
    signal=np.zeros((len(nodes),2))
    for u in range(len(nodes)):
        side,lo,count,m=nodes[u]
        if side:
            for h in range(lo,lo+count):
                freq[h]=freq[u]/count
                root[h]=root[u]
    for u in range(len(nodes)-1,-1,-1):
        side,lo,count,m=nodes[u]
        if not side:
            continue
        for j in range(0,G,2):
            x=y=z[lo,j]
            for h in range(lo+1,lo+count):
                x=min(x,z[h,j])
                y=max(y,z[h,j])
            credit[root[u],turns[u],j//2]+=freq[u]*(y-x)*.5
            if j==2:
                signal[u,0]=side*(y-x)*.5
        signal[u,1]=side*(count-1)
        for h in range(lo,lo+count):
            for j in range(2):
                signal[u,j]+=signal[h,j]/count
    return signal,credit


@njit(cache=True)
def delayed(nodes,turns,draw,q,delay,detailed):
    z=draw.copy()
    # First maximizer is a deterministic tie rule, common to all priors.
    moves=np.zeros((len(nodes) if detailed else 0,draw.shape[1]),np.int32)
    for u in range(len(nodes)-1,-1,-1):
        if turns[u]>=delay:
            continue
        side,lo,count,m=nodes[u]
        if side==0:
            continue
        for j in range(draw.shape[1]):
            a=lo
            t=0.
            for h in range(lo,lo+count):
                t+=z[h,j]
                if side*(z[h,j]-z[a,j])>1.e-11:
                    a=h
            z[u,j]=q*z[a,j]+(1.-q)*t/count
            if detailed and side==1:
                moves[u,j]=a
    return z,moves


@njit(cache=True)
def offerings(nodes,exact,signal,pay,offer_count):
    # Myopic values assume announcement before the other side moves.
    rows=np.empty((offer_count,6))
    for u in range(len(nodes)):
        side,lo,count,m=nodes[u]
        if side==1:
            for j in range(count):
                h=lo+j
                rows[m+j,0]=exact[h,2]+exact[h,3]
                rows[m+j,1]=signal[h,0]
                rows[m+j,2]=signal[h,1]
                rows[m+j,3]=exact[h,2]
                rows[m+j,4]=exact[h,3]
                rows[m+j,5]=pay[h]
    return rows


@njit(cache=True)
def choose(nodes,x):
    moves=np.zeros((len(nodes),P),np.int32)
    for u in range(len(nodes)):
        side,lo,count,m=nodes[u]
        if side==1:
            # 0 uniform, 1-3 delay-aware alternative priors
            for j in range(4,P-2):
                a=m
                for k in range(m+1,m+count):
                    if x[k,j]-x[a,j]>1.e-10:
                        a=k
                moves[u,j]=lo+a-m
    return moves


@njit(cache=True)
def deploy(nodes,turns,draw,delay,planned,chosen):
    z=np.empty((len(nodes),P))
    for u in range(len(nodes)-1,-1,-1):
        side,lo,count,m=nodes[u]
        if turns[u]>=delay or not side:
            z[u]=draw[u]
        elif side==1:
            z[u,0]=0.
            for h in range(lo,lo+count):
                z[u,0]+=z[h,0]/count
            for j in range(1,4):
                z[u,j]=z[planned[u,j-1],j]
            for j in range(4,P-2):
                z[u,j]=z[chosen[u,j],j]
            z[u,P-2]=z[planned[u,4],P-2]
            z[u,P-1]=z[planned[u,3],P-1]
        else:
            for j in range(P):
                r=z[lo,j]
                for h in range(lo+1,lo+count):
                    r=min(r,z[h,j])
                z[u,j]=r
    return z


@njit(cache=True)
def independent(nodes):
    # Expected Black payoff under independent fair binary leaf assignments
    # followed by perfect pursuit. Leaves distinguish complete histories.
    p=np.empty(len(nodes))
    for u in range(len(nodes)-1,-1,-1):
        side,lo,count,m=nodes[u]
        if side==0:
            p[u]=.5
            continue
        w=1.
        for h in range(lo,lo+count):
            w*=p[h] if side==-1 else 1.-p[h]
        p[u]=w if side==-1 else 1.-w
    return 2*p-1


def all_moves(nodes,y,expert,signal,pri,players,history):
    x=board_features(y)
    f=players(x)
    r=offerings(nodes,expert,signal,expert@pri[:,-1],len(y))
    values=np.zeros((len(y),P))
    values[:,4:9]=r[:,:5]
    values[:,9]=x[:,-9]+x[:,-8]
    values[:,10]=r[:,5]
    values[:,P-3]=offerings(nodes,expert,signal,history,len(y))[:,5]
    values[:,11:11+len(SCHOOL)]=f[...,2]+f[...,3]
    for i,name in enumerate(('one_of_many','joint','compact')):
        values[:,11+len(SCHOOL)+i]=f[:,SCHOOL.index(name)]@pri[:,-1]
    return choose(nodes,values)


def assessment(x,player,horizon,rng):
    n=x.shape[1]
    size=len(x)
    weight=priors(n)
    nodes,pay,y,names,turns,marks=trees(x,identify=True)
    ix=nodes[:,0]!=0
    assert np.all(nodes[ix,0]==1-2*(turns[ix]%2))
    assert np.max(turns[ix])<horizon
    base=known(nodes,pay,0.)
    signal,c=derivative(nodes,base,turns,size,horizon)
    credits=c@(2*weight[::2])
    series=[]
    programs=[]
    blinds=[]
    arbit=[]
    for q in SKILLS:
        offered=[]
        z=known(nodes,pay,q)
        draw=z@weight
        if q==1:
            history=independent(nodes)
            trained=all_moves(nodes,y,z,signal,weight,player,history)
            draw=np.column_stack((draw,history))
        for delay in range(horizon+1):
            detail=q==1 and delay in DELAYS
            a,b=delayed(nodes,turns,draw,q,delay,detail)
            offered.append(a[:size,:C].copy())
            if q==1:
                arbit.append(a[:size,C].copy())
            if detail:
                for j,listing in ((3,programs),(4,blinds)):
                    value=deploy(nodes,turns,draw[:,j],delay,b,trained)[:size]
                    assert np.all(value<=a[:size,j:j+1]+1.e-9)
                    plan=P-1 if j==3 else P-2
                    assert np.max(abs(value[:,plan]-a[:size,j]))<1.e-9
                    listing.append(value.copy())
        series.append(np.stack(offered,axis=1))
    study=np.stack(series,axis=1)
    assert np.max(abs(study[:,:,-1]))<1.e-9
    expected=(study[:,:,:-1]-study[:,:,1:])*(-1.)**np.arange(horizon)[None,None,:,None]
    assert expected.min()>=-1.e-9
    out=np.stack(programs,axis=1)
    assert np.max(np.abs(out[:,0,10]-study[:,-1,1,-1]))<1.e-9
    labels,group=decks(nodes,pay,marks,rng)
    card=np.stack([delayed(nodes,turns,labels,1.,j,False)[0][:size] for j in range(7)],axis=1)
    info=np.array([len(nodes),len(y),*group])
    lotteries=np.stack(arbit,axis=1)
    assert np.min((lotteries[:,:-1]-lotteries[:,1:])*(-1.)**np.arange(horizon))>=-1.e-9
    return dict(mapped=card,study=study,credits=credits,program=out,arbit=lotteries,
                blind=np.stack(blinds,axis=1)),info


def sample_trials(work,n,i,size,depth):
    folder=work/'draws'/str(n)
    folder.mkdir(parents=True,exist_ok=True)
    file=folder/f'{i}_{size}_{depth}.npz'
    if file.is_file():
        return
    horizon=2*depth+1
    now=time.perf_counter()
    seed=int(np.random.SeedSequence([61077,n,i,depth]).generate_state(1)[0])
    rng=np.random.default_rng([9823,n,i,depth])
    x=sample(n,size,0,depth,depth,seed)[0]
    player=make(work,n,i,labels=SCHOOL)
    reports=[]
    notes=[]
    batch=16
    for start in range(0,size,batch):
        stats,info=assessment(x[start:start+batch],player,horizon,rng)
        reports.append(stats)
        notes.append(info)
    total=np.sum(notes,0)
    temp=file.with_suffix('.partial')
    with open(temp,'wb') as f:
        np.savez(f,seed=seed,meta=total,skills=SKILLS,delays=DELAYS,priors=PRIORS,
                    names=STRATEGIES,**{k:np.concatenate([s[k] for s in reports]) for k in reports[0]})
    temp.replace(file)
    print(n,i,size,depth,total,round(time.perf_counter()-now,2),flush=True)


if __name__=='__main__':
    for x in map(int,sys.argv[4:]):
        sample_trials(Path(sys.argv[1]),8 if x<1000 else 12,x%1000,int(sys.argv[2]),int(sys.argv[3]))
