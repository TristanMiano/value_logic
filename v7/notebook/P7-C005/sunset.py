"""When to defer to, retire or reverse the proxy for a permanent right?"""
from pathlib import Path
import sys,time
import numpy as np
from numba import njit
from gate_eval import read
from gate import GATES,H,F,START,NOISE
from courts import place,candidates,tally,respond,shuffle,court,simulate

RATES=(3,5)
DIV=(0,4,8,12,16,24,32,42)
PLANS=('retain','at4','at8','at12','at16','at24','at32','erase','delay','reverse',
       'flip8','flip16','double','half','boost8','boost16','early8','keep8')
QUANTITY=len(PLANS)
POINTS=(7,5)


def schedule():
    # Multiplier applied to the current endpoint incentive. Index by holes
    # just before acting. No action needs an earlier turn than 42.
    x=np.arange(49)
    rows=[(x>k)*1. for k in DIV]+[
        (x<=16)*1.,np.full(49,-1.),np.where(x<=8,-1.,1.),
        np.where(x<=16,-1.,1.),np.full(49,2.),np.full(49,.5),
        np.where(x<=8,0.,2.),np.where(x<=16,0.,2.),
        (x>8)*.5,(x<=8)*1.]
    a=np.stack(rows)
    assert len(a)==QUANTITY
    return a


@njit(cache=True)
def mutate(board,idx,dirs,p,act,gate,seed):
    place(board,act,p,dirs)
    if idx[act]==H:
        if gate<0.:
            board[act]=2
        elif shuffle(seed+73857*act+198327771)>=gate*4294967296.:
            board[act]=-p


@njit(cache=True)
def total(board,idx):
    s=0
    for j in range(22,78):
        if idx[j]>=4:
            s+=board[j]
    return s


@njit(cache=True)
def trial(ledger,foe,role,charges,seed,side,gate,epsilon,foe_noise):
    b,dirs,k=court(H)
    moves=np.empty(64,np.int32)
    p=1
    ply=passes=0
    w=ledger.copy()
    claims=0
    while passes<2:
        code=seed+191*ply+39107*passes+33*p
        if p==side:
            w[H]=ledger[H]*charges[48-ply]
            act=respond(b,dirs,moves,p,w,k,code,1. if ply<START else epsilon)
        else:
            act=respond(b,dirs,moves,p,foe,k,code,1. if ply<START else foe_noise)
        if act<0:
            passes+=1
        else:
            mutate(b,k,dirs,p,act,gate,seed)
            claims+=int(p==side and k[act]==H and ply>=START)
            ply+=1
            passes=0
        p=-p
    return side*role*total(b,k),claims


@njit(cache=True)
def timing(ledger,foe,rates,purposes,plans,seed):
    count=seed.shape[-1]
    out=np.zeros((len(rates),2,len(plans),count,2),np.int16)
    for j in range(len(rates)):
        for r in (0,1):
            for k in range(len(plans)):
                for l in range(count):
                    s=seed[j,r,l]
                    side=1-2*(l%2)
                    z,q=trial(ledger[j,r],foe[j,r],purposes[r],plans[k],
                             s,side,rates[j],NOISE,NOISE)
                    out[j,r,k,l,0]=z
                    out[j,r,k,l,1]=q
                    if k==0 and l<6:
                        y=simulate(H,s,side,ledger[j,r],foe[j,r],NOISE,NOISE,
                                   1.,1.,START,rates[j])
                        assert z==purposes[r]*y[4:].sum()
    return out


def specialists(work,i,rates=RATES):
    z,_=read(work,i)
    return (z[:2,list(rates)]*np.array([1.,-1.])[:,None,None]).transpose(1,0,2).copy()


def apply(work,i,other,reps):
    d=work/'sun'
    d.mkdir(exist_ok=True,parents=True)
    dest=d/f'{i}_{other}_{reps}.npz'
    if dest.exists():
        return
    start=time.perf_counter()
    ours=specialists(work,i)
    them=specialists(work,other)
    rates=np.array(GATES)[list(RATES)]
    rng=np.random.default_rng([289303,i,other])
    seeds=rng.integers(500,2**31,size=(len(RATES),2,reps),dtype=np.int64)
    out=timing(ours,them,rates,np.array([1,-1]),schedule(),seeds)
    with open(dest.with_suffix('.part'),'wb') as f:
        np.savez_compressed(f,returns=out,plans=PLANS,seed=seeds,ours=ours,them=them)
    dest.with_suffix('.part').replace(dest)
    print(i,other,reps,round(time.perf_counter()-start,2),flush=True)


if __name__=='__main__':
    for i in map(int,sys.argv[4:]):
        apply(Path(sys.argv[1]),i,i+int(sys.argv[3]),int(sys.argv[2]))
