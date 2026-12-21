"""Third relay study. Test the nonuniform limit on new qualifications."""
from pathlib import Path
import sys

import numpy as np

from relay import rng, estimate, grade, table
from powers import compare, conditional, average, costs, exhibition

MARKS=np.array([[0,4,1,3]*2,[0,3,4,1,1,3,4,0],[0,4,3,1,1,4,3,0],list(range(8))])
LABEL=('R','A','B','W')
CHARGES=np.array([0.]*4+[.002]*4)
LAPS=(256,512,1024,2048,4096,65536)
N=16384


def approx(m):
    a,b=np.sqrt([3.7,1.3])/(.4*np.sqrt(2*np.pi*m))
    r=(1.+a-b)/16.
    u=.1*(1.-a-b)/(1.+a-b)
    return .005*(1.-(1.-a-b)**2/(1.-(a-b)**2))+r/(1.+3*r)*(u*u+.01)


def offers(gen,p,h,m):
    x,y=p.T
    cond=.5*np.column_stack([1-x,x,1-y,y])
    probs=np.column_stack([(1-h[:,None])*cond,h[:,None]*cond])
    counts=gen.multinomial(m,probs)
    assert (counts.sum(1)==m).all()
    z=MARKS@counts.T
    z[:3]//=m
    z[3]=z[3]*4//(7*m)
    return np.minimum(z,3)


def classify_exhibition(t,j):
    if t!=3:
        return exhibition(MARKS[t],4,j,0.)
    # Treat a W score s as an expected award of 4s/7 on a 0..4 scale.
    # The exhibition constructor only needs the resulting discrete label.
    return exhibition(np.minimum(np.arange(8)*4//7,3),4,j,0.)


EX=[[classify_exhibition(t,j) for j in (0,1)] for t in range(4)]


def solve(z0,z1,p,y,j):
    predicted=np.zeros(8)
    regret=np.zeros(8)
    switch=np.zeros((2,8))
    direct=2*np.var((p[:,j]-.5)*.25)
    for t in range(4):
        r,d=compare(*conditional(z0[t],y[:,j],4))
        s,true=compare(*conditional(z1[t],(p[:,j]-.5)*.25,4))
        constraints=EX[t][j]
        q,zero=average(r,d,constraints,.5)
        # The tagged school uses the best estimated bid for every
        # route pair and makes no wager between tied exhibitions.
        fitted=costs(r,d,constraints,.5,q,zero,d)
        actual=costs(s,true,constraints,.5,q,zero,d)
        explained=np.sum(r*d**2)
        missed=direct-np.sum(s*true**2)
        assert missed>-1e-10
        pred=.5*explained-fitted[[1,2]]
        loss=.5*missed+actual[[1,2]]
        predicted[[t,t+4]]=pred
        regret[[t,t+4]]=loss
        x=q[constraints[3]]
        switch[0,t]=(x>.03).mean()
        switch[1,t]=(x>.04).mean()
    return predicted-CHARGES,regret+CHARGES,switch


def one(key):
    gen=rng(key,70)
    p=np.array([.1,.9])[gen.integers(2,size=(2*N,2))]
    h=gen.random(len(p))
    y=estimate(gen,p[:N])
    records=[]
    for a,h0 in enumerate((h,(2*h-.5).clip(0.,1.))):
        for j,m in enumerate(LAPS):
            z=offers(rng(key,71,a,j),p,h0,m)
            scores=np.stack([z[1,N:]==1,z[1,N:]==2])
            rate=np.array([s[(p[N:]==target).all(1)].mean()
                           for s,target in zip(scores,(.1,.9))])
            # Independent estimates for roles, same school and qualifying evidence.
            est,loss,bids=map(np.stack,zip(*(solve(z[:,:N],z[:,N:],p[N:],y,k)
                                           for k in range(2))))
            join=est.mean(0).argmax()
            pick=est.argmax(1)
            regret=loss.mean(0)
            records.append(dict(cross=rate,cost=regret,benefit=est.mean(0),tag=join>=4,
                                custom=np.all(pick==[1,2]),member=np.mean(pick>=4),
                                winner=np.eye(8)[join],
                                ineff=regret[join]-regret.min(),actual=regret[join],
                                division=regret[join]-loss[np.arange(2),pick].mean(),
                                alteration=bids.mean(0)[:,join],ifA=bids.mean(0)[:,1]))
    return {k:np.stack([r[k] for r in records]).reshape(2,len(LAPS),*np.shape(records[0][k]))
            for k in records[0]}


def analyze(out,keys,d):
    def ask(t,m,phi=0):
        return d[t][:,phi,LAPS.index(m)].astype(float)
    def adv(m,phi=0):
        x=ask('cost',m,phi)
        return x[:,1]-x[:,4]
    predicted=np.array(list(map(approx,LAPS)))
    mae=np.mean(abs(d['cost'][:,0,1:,1]-predicted[1:]),axis=1)
    largest=LAPS[-1]
    checks=[
        ('R256',adv(256),'>',.00025),
        ('R512',adv(512),'>',.00005),
        ('A1024',-adv(1024),'>',.00003),
        ('A65536',-adv(largest),'>',.00060),
        ('approx',mae,'<',.00015),
        ('Rshock',adv(largest,1),'>',.0005),
        ('early',ask('tag',256),'>',.85),
        ('late',ask('tag',largest),'<',.15),
        ('atom',ask('tag',largest,1)-ask('tag',largest),'>',.75),
        ('decline',ask('tag',512)-ask('tag',1024),'>',.45),
        ('private',ask('custom',largest),'>',.85),
        ('true',ask('cost',largest,1)[:,1]-ask('cost',largest)[:,1],'>',.001)]
    grade(out,'limit_tests',checks,keys)
    metrics=[]
    options=[]
    for i,j in np.ndindex(2,len(LAPS)):
        avg={k:x[:,i,j].mean(0) for k,x in d.items()}
        row=dict(starts=('uniform','atoms')[i],heats=LAPS[j])
        errors=avg['cost']
        metrics.append(dict(**row,low=avg['cross'][0],high=avg['cross'][1],A=errors[1],
                            forecast=predicted[j] if i==0 else '',Rtag=errors[4],
                            tag=avg['tag'],separate=avg['custom'],own_tag=avg['member'],
                            regret=avg['actual'],gap=avg['ineff'],divide=avg['division'],
                            paid03=avg['alteration'][0],paid04=avg['alteration'][1],
                            ifA03=avg['ifA'][0],ifA04=avg['ifA'][1]))
        for k,label in enumerate(LABEL+tuple(t+'+' for t in LABEL)):
            options.append(dict(**row,school=label,chosen=avg['winner'][k],
                                estimated=avg['benefit'][k],loss=errors[k]))
    table(out,'limit',metrics)
    table(out,'options',options)


def run(out,first=612000,n=96):
    keys=np.arange(first,first+n)
    (out/'scratch').mkdir(exist_ok=True,parents=True)
    blocks=[]
    for i,k in enumerate(keys):
        if i%12==0:
            print('block',k,flush=True)
        blocks.append(one(int(k)))
    d={k:np.stack([s[k] for s in blocks]) for k in blocks[0]}
    for arr in d.values():
        assert np.isfinite(arr).all()
    np.savez(out/'scratch'/'limit.npz',keys=keys,**d)
    analyze(out,keys,d)


if __name__=='__main__':
    run(Path(sys.argv[1]),*map(int,sys.argv[2:]))
