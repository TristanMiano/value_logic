"""A controlled precision intervention on the incumbent. Success buyer, minus world."""
from pathlib import Path
import sys
import numpy as np
from renewal import state, gross, MASS
from school import save

STEPS=256
SIZE=384
SEED=91003
SIZES=[24,96,384,1536,6144,24576,98304]
FEES=[.016,.0025,.0005,0.,-.0008,-.004]
KEEP=.98
# World identical in observed and follow-up phases.
P,Q=state(-.18)
RESPONSE=Q[0]
PRIOR=np.array([[[.71,.08],[.71,.08]], [[.455,.59],[.455,.59]]])
N0=24*np.broadcast_to(MASS,(2,2,2))
S0=PRIOR*N0
# Joint counts: for each band the two possible labels are observed under 3 states.
LAW=np.stack([1-P,P],axis=-1)/6


def quotes(v,h):
    f=gross(v)@MASS-gross((v@MASS)[...,None])[...,0]
    return (1-h[:,None])*f[:,:,0]+h[:,None]*f[:,:,1]


def record(n,block,time):
    # Independent seeds per block, same latent counts for all fee paths.
    rng=np.random.default_rng(np.random.SeedSequence([SEED,block,time]))
    a=rng.multinomial(block,LAW.ravel(),size=n).reshape(n,2,3,2)
    yes=a[:,:,[0,2],:].swapaxes(1,2)
    total=a.sum(axis=2)
    both=np.stack([total[:,None]-yes,yes],axis=3)
    return both.sum(-1),both[...,1],total[:,1].sum(1)


def paths(block,method,stages=(STEPS,STEPS)):
    # Incumbent L has a stock of observations equal to the mean stationary
    # discounted exposure if used throughout, with the exact conditional rates.
    n=SIZE
    scale=block/(1-KEEP)
    counts=np.zeros((n,2,2,2))
    counts[:,0]=scale*N0[0]/N0[0].sum()
    right=counts*RESPONSE
    high=np.full(n,scale/2)
    total=scale
    first=np.zeros((len(FEES),n),int)
    critical=np.full(n,-2.)
    policies=np.zeros((len(FEES),n,2,2,2))
    credit=np.zeros_like(policies)
    policies[:]=counts
    credit[:]=right
    freq=np.zeros_like(first,dtype=float)
    late=np.zeros_like(first,dtype=float)
    cash=np.array(FEES)[:,None]
    strength=np.zeros_like(freq)
    for t in range(sum(stages)):
        charge=cash if t<stages[0] else .016
        before=(1+high)/(2+total)
        candidate=quotes((right+S0)/(counts+N0),before)
        incumbent=np.maximum(0.,candidate[:,0]-.016)
        if t<stages[0]:
            critical=np.maximum(critical,candidate[:,1]-incumbent)
        nn,ss,above=record(n,block,t)
        if method=='exact':
            nn=block*N0[None]/48
            ss=nn*RESPONSE
            above=block/2
        # Without the challenger, only L is acquired on the baseline path.
        alive=(incumbent>0)[:,None,None]
        counts*=KEEP
        right*=KEEP
        counts[:,0]+=nn[:,0]*alive
        right[:,0]+=ss[:,0]*alive
        high=high*KEEP+above
        total=total*KEEP+block
        # Coupled trials. All fee levels see identical blocks and labels.
        v=(credit+S0)/(policies+N0)
        h=np.broadcast_to(before,(len(FEES),n))
        est=quotes(v.reshape(-1,2,2,2),h.ravel()).reshape(len(FEES),n,2)
        left=est[:,:,0]-.016
        take=est[:,:,1]-charge>np.maximum(left,0.)
        if t<stages[0]:
            first[(first==0)&take]=t+1
            strength+=take
        else:
            freq+=take
            if t>=sum(stages)-32:
                late+=take
        buy=np.stack([(~take)&(left>0),take],axis=2)
        policies*=KEEP
        credit*=KEEP
        policies+=buy[:,:,:,None,None]*nn
        credit+=buy[:,:,:,None,None]*ss
    assert np.array_equal(cash<critical,first>0)
    for j,f in enumerate(FEES):
        yield dict(method=method,block=block,price=f,
          crit05=np.quantile(critical,.05),critical=np.median(critical),
          crit95=np.quantile(critical,.95),ever=(first[j]>0).mean(),
          capped_day=np.where(first[j]>0,first[j],stages[0]+1).mean(),
          during=(strength[j]/stages[0]).mean(),after=(freq[j]/stages[1]).mean(),
          final=(late[j]/32).mean(),
          first_8=((first[j]>0)&(first[j]<=8)).mean())


def run():
    for m in ['exact','sample']:
        for b in SIZES:
            yield from paths(b,m)


if __name__=='__main__':
    save(Path(sys.argv[1])/'promotion.csv',run())
