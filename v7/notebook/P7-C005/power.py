"""Predeclared anonymous pair comparisons at increasing strategic depth."""
import sys
from pathlib import Path
import numpy as np
from endings import samples,BILLS
from book import table,grade

MAIN=(0,1,2,4,5,6,10,14,15,16,21,22,23,24,25,26,27,28,29,30,31)


def summarize(g,j):
    v=g['v'].astype(float)
    c=v[:,0,:,j]-v[:,1,:,j]
    count=g['tally'][:,0,2]-g['tally'][:,1,2]
    aux=(g['aux'][:,0]-g['aux'][:,1]).astype(float)
    a,b,h,l=c[:,3],c[:,4],c[:,5],c[:,6]
    u=c[:,0]
    k=(a+b)*.5
    d=(a-b)*.5
    mean=np.mean
    def play(pred,truth):
        return mean(np.sign(pred)*truth)*.5
    same=play(k,k)
    reverse=play(d,d)
    score=play(l,k)
    return dict(early=play(l,(c[:,1]+c[:,2])*.5),advice=score,
           plus=play(l,a),minus=play(l,b),best_same=same,best_reverse=reverse,
           private=.25*mean(abs(a)+abs(b)),control_regret=same-score,
           uniform=play(u,d),skew=play(u+h,d),uninformed=play(u,k),
           spread=play(count,k),mobility=play(aux[:,1]+aux[:,2],k),
           corners=play(aux[:,6],k),material=play(aux[:,0],k),
           agree=mean(a*b>0),opposed=mean(a*b<0),
           half_agree=mean(c[:,1]*c[:,2]>0),half_opposed=mean(c[:,1]*c[:,2]<0),
           alone=mean((a*b==0)&(a!=b)),both_tie=mean((a==0)&(b==0)),
           derivative=mean(abs(l)),new=mean(abs(k)),
           half_new=mean(abs(c[:,1]+c[:,2])*.5))


def block(work,n,i):
    folder=work/'strategy'/str(n)
    folder.mkdir(exist_ok=True,parents=True)
    rows=[]
    for vacancy in (5,6,7,8,9):
        seed=int(np.random.SeedSequence([8204,n,i,vacancy]).generate_state(1)[0])
        g=samples(n,seed,512 if vacancy<9 else 96,vacancy,vacancy)
        np.savez(folder/f'{i}_{vacancy}.npz',**g)
        for j in MAIN:
            rows.append(dict(n=n,block=i,empty=vacancy,goal=BILLS[j],positions=len(g['x']),
                             nodes=int(g['tally'][:,:,0].sum()),leaves=int(g['tally'][:,:,1].sum()),
                             **summarize(g,j)))
    table(work,f'power_{n}_{i}',rows)


def score(work):
    import pandas as pd
    src=[]
    keys=list(range(101,133))
    for n in (8,12):
        for i in keys:
            a=pd.read_csv(work/'tables'/f'power_{n}_{i}.csv')
            assert np.all((a.n==n)&(a.block==i)) and len(a)==5*len(MAIN)
            src.append(a)
    f=pd.concat(src,ignore_index=True)
    tests=[]
    def add(n,k,v,op,z):
        tests.append((f'n{n}_'+k,v.to_numpy(),op,z))
    for n in (8,12):
        for m,gap,minpay in [('victory',.015,.025),('margin',.10,.5)]:
            def get(d):
                sub=f[(f.n==n)&(f['empty']==d)&(f.goal==m)]
                assert list(sub.block)==keys
                return sub
            z=get(7)
            add(n,m+'_share',z.advice-.75*z.best_same,'>',0)
            add(n,m+'_count',z.advice-z.spread,'>',gap)
            add(n,m+'_plus',z.plus,'>',minpay)
            add(n,m+'_minus',z.minus,'>',minpay)
            if m=='victory':
                add(n,m+'_strict',z.agree,'<',.05)
                add(n,m+'_alone',z.alone,'>',.20)
            else:
                add(n,m+'_strict',z.agree,'>',.25)
                add(n,m+'_opposite',z.best_reverse-z.best_same,'>',0)
            r=get(9)
            add(n,m+'_long',r.advice-.60*r.best_same,'>',0)
    grade(work,'power_tests',tests,keys)
    measures=f.drop(columns=['block','nodes','leaves','positions'])
    table(work,'power',measures.groupby(['n','empty','goal'],as_index=False).mean().to_dict('records'))
    census=f[f.goal=='victory'].groupby(['n','empty'],as_index=False)[['nodes','leaves','positions']].sum()
    table(work,'power_size',census.to_dict('records'))


if __name__=='__main__':
    work=Path(sys.argv[1])
    if len(sys.argv)==2:
        score(work)
    else:
        for key in sys.argv[2:]:
            k=int(key)
            block(work,8 if k<200 else 12,k%100+100)
