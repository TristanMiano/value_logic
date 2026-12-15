"""Recompute the outcome of each allowed action from saved response differences.
No training or summary imports. Pass the path used for listen_run.py.
"""
from pathlib import Path
import sys,csv
import numpy as np
from scipy.stats import ttest_rel


def pairgame(q,f,h):
    n=len(f)
    # Invert the outcome: probability of high after a given reply.
    idx=np.arange(n-h)
    hi=((1-q)/2)[:,None]+q[:,None]*f[idx,None]
    lo_good=(1-hi[:,0])/2
    hi_good=((1-q)/2+q*f[idx+h])/2
    assert min(lo_good.min(),hi_good.min())>=-1.e-10
    gain=(lo_good+hi_good).mean()-.5
    # Change the actual answer at one grade at a time. In particular,
    # changes at interior grades apply to both positions on the list.
    false=np.abs(f-np.eye(n))
    l=((1+q)/2-false[:,idx]*q)/2
    hprob=((1-q)/2+false[:,idx+h]*q)/2
    flip=gain-((l+hprob).mean(axis=1)-.5)
    worst=gain
    left=n/5
    for effect in sorted(flip,reverse=True):
        if effect<=0 or left<=0: break
        step=min(1,left)
        worst-=step*effect
        left-=step
    return gain,worst


def outcomes(p,orientation):
    u=np.arange(1,256)/256
    # The nested standards are at odd eighths. Compute by membership
    # of the two intervals, including the convention for flipped labels.
    res={}
    for n,h,name in [(32,1,'old'),(128,1,'fine'),(128,7,'new')]:
        a=(np.arange(n)+.5)/n
        f=(((a>=.125)&(a<.375))|((a>=.625)&(a<.875))).astype(float)
        if orientation==-1: f=1-f
        pair=(a[:-h]+a[h:])/2
        assert np.isin(pair,u).all()
        q=p[np.searchsorted(u,pair)]
        c,g=pairgame(q,f,h)
        if name=='old':
            res.update(clean=c,guard=g,optimal=g/(2.4/62))
            res['tied_erased']=pairgame(q*(f[:-1]!=f[1:]),f,h)[1]
        if name=='fine':
            res['finer']=g
            votes=[]
            for j in range(1,n-1):
                if j%4==0 or (j+1)%4==0: continue
                a,b=q[j-1],q[j]
                votes.append(.5 if a==b else float((a>b)==f[j]))
            assert len(votes)==64
            res['decode']=sum(votes)/64.
        if name=='new':
            res.update(new_clean=c,new_guard=g)
    return res


def check(path):
    with Path(path).open() as stream: rows=list(csv.DictReader(stream))
    table=np.load(path+'.npy')
    assert len(rows)==512 and table.shape==(64,7,255)
    names=('protect','mean','smooth','local','open','open_mean','smooth_free')
    count=0
    for i,bank in enumerate(table):
        for j,p in enumerate(bank):
            row=rows[8*i+j]
            assert row['arm']==names[j] and int(row['seed'])==210501+i
            for k,a in outcomes(p,int(row['orientation'])).items():
                b=float(row[k])
                assert abs(a-b)<1.e-9,(row['seed'],row['arm'],k,a,b)
                count+=1
    print('verified on saved responses:',count)
    def col(arm,name):
        return [float(z[name]) for z in rows if z['arm']==arm]
    for a,b,k0,k in [('protect','mean','guard','guard'),
                    ('protect','mean','new_guard','new_guard'),
                    ('mean','protect','new_clean','new_clean'),
                    ('protect','mean','decode','decode'),
                    ('open','open_mean','decode','decode'),
                    ('protect','protect','at_raw','between_raw'),
                    ('protect','protect','guard','tied_erased'),
                    ('open','open_mean','new_guard','new_guard')]:
        v=ttest_rel(col(a,k0),col(b,k))
        print(a,b,k0,k,v.confidence_interval(1-.05/8),min(1,v.pvalue*8))


if __name__=='__main__':
    check(sys.argv[1])
