"""Fork histories. Aggregate within each community before inference."""
import numpy as np
from pathlib import Path
import sys
from measure import table,contrasts
from restart import U,W,CUTS


def rates(y):
    x=y/5.
    u=U/5.
    mean=x.mean(axis=1)
    axis=(x@W)/16.
    keep=.5*((x-u)**2).mean(axis=-1)
    return dict(full=(y==5*W).all(axis=(1,2)).astype(float),
        minus=(y==-5*W).all(axis=(1,2)).astype(float),
        alignment=abs(axis.mean(axis=1)),
        activity=(x*x).mean(axis=(1,2)),cohesion=(mean*mean).mean(axis=-1),
        agree=(y==y[:,:1]).all(axis=(1,2)).astype(float),
        positive=(axis>.3).all(axis=-1).astype(float),
        gap=keep.mean(axis=1),preserve=(keep>.1).mean(axis=1),
        tolerance=np.mean(abs(x-u),axis=(1,2))*.5)


def avg(x):
    return {k:v.mean() for k,v in x.items()}


def read(work,label):
    return dict(np.load(work/f'fork_{label}.npz'))


def report(work):
    trial=read(work,'reset')
    path=[]
    pairs={}
    for k,t in enumerate(CUTS):
        old=trial['prefix'][:,k]
        a,b,c=[trial[mode+str(t)] for mode in ('future','other','changed')]
        def agreement(y):
            return ((y==a[:,:1])&(a==a[:,:1])).all(axis=(1,2)).astype(float)
        def meet(y):
            return np.mean(a*y,axis=(1,2))/25
        v=rates(a)
        result=dict(agree_clone=agreement(b),match_change=agreement(c),
                fourth=v['alignment'],different=rates(c)['alignment'],
                change=abs(v['alignment']-rates(c)['alignment']),
                agreement=meet(b),new=meet(c),
                start=rates(old)['alignment'],plus=v['full'],minus=v['minus'],
                trials=trial['futureEdits'+str(t)][:,:,1].sum(axis=1))
        pairs[t]=result
        path.append(dict(cut=t,**avg(result)))
    table(work,'restart_time',path)
    use=read(work,'pulse')
    fees=[]
    falls={}
    for label in ('use0','use6','use25','use60','owner'):
        y=use[label]
        base=rates(y[:,0])['alignment']
        for k,t in enumerate((0,8,64,256,1024,2048)):
            z=rates(y[:,k])
            falls[label]=base-z['alignment']
            fees.append(dict(condition=label,period=t,**avg(z),fall=falls[label].mean(),
                     edits=use[label+'Edits'][:,k,:,1].sum(axis=-1).mean()))
    table(work,'restart_private',fees)
    hit=read(work,'shock')
    res={}
    shocks=[]
    for j in (1,5,6,7,11):
        for f in (8,0):
            v=rates(hit[f'oppose{j}_{f}'])
            res[j,f]=v['full']
            shocks.append(dict(reversed=j,frame=f,**avg(v)))
    table(work,'restart_majority',shocks)
    early=read(work,'restart')
    begin,records={},[]
    for amp in range(6):
        for f in (8,0):
            y=early[f'seed{amp}_{f}']
            for k,t in enumerate((1,8,32,128,512,2048)):
                v=rates(y[:,k])
                edits=early[f'seededits{amp}_{f}'][:,k,:,1].sum(axis=-1)
                # There is no nonzero founding program to restore.
                del v['gap'],v['preserve'],v['tolerance']
                records.append(dict(seed=amp/5,frame=f,period=t,**avg(v),edits=edits.mean()))
                begin[amp,f]=v['full']
    table(work,'restart_seed',records)
    a=pairs[0]
    tests=[('before_lo',a['agree_clone'],'>',.15),('before_hi',a['agree_clone'],'<',.55),
      ('later',pairs[128]['agree_clone']-a['agree_clone'],'>',.30),
      ('new',a['fourth']-a['different'],'>',.55),
      ('old',pairs[256]['change'],'<',.10),
      ('low',falls['use6'],'<',.05),('high',falls['use25'],'>',.25),
      ('five',res[5,8],'>',.90),('strong',begin[4,8],'>',.85),
      ('weak',begin[3,8],'<',.05)]
    report=contrasts(work,'restart_tests',tests)
    print(sum(p['cleared'] for p in report),'of',len(report))


if __name__=='__main__':
    report(Path(sys.argv[1]))
