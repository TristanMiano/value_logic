"""P7-C010. Summaries of private authority, budget and skill comparisons."""
import sys
from pathlib import Path
import numpy as np
from base import table,grade,check_finite
from cross import KEYS,SCHEDULE,WIDTH,WORLDS,filename


def collect(out,a,b,w,batch=64):
    blocks=[]
    for k in range(0,len(KEYS),batch):
        with np.load(filename(out,a,b,w,KEYS[k])) as f:
            np.testing.assert_array_equal(f['keys'],KEYS[k:k+batch])
            np.testing.assert_array_equal(f['steps'],SCHEDULE)
            blocks.append({u:f[u] for u in f if u not in ('keys','steps')})
    data={u:np.concatenate([z[u] for z in blocks],1) for u in blocks[0]}
    check_finite(*data.values())
    return data


def use(z):
    v=dict(z)
    q0=1.-z['p00']
    q1=1.-z['p01']
    q2=1.-z['p10']
    est=np.zeros_like(q0)
    np.divide(q1*q2,q0,out=est,where=q0>0.)
    product=q1-est.clip(0.,1.)
    capped=(z['p01']+z['p10']-z['p00']).clip(0.,1.)-z['p01']
    bid=z['bad']
    v.update(arb=bid-z['other'],product=product,perr=abs(product-bid),
             berr=abs(bid),add=abs(capped-bid),one=abs(q1-bid),
             weak=abs(z['good']-bid),fails=abs(product-bid)>.05,
             group=bid>.10,both=np.repeat(((bid[:,::2]>.10)&(bid[:,1::2]>.10)),2,axis=1),
             loss=.5*(.10*z['waste']+.40*(1.-z['use'])),
             cost=.10*z['waste'])
    return v


def matches(out,results):
    # One record per learner with first narrow time 256 or 1024. Pick a time
    # from the wider sibling's own path. No extrapolation.
    rows=[]
    for a,b in WORLDS:
        z=results[a,b,8]
        for t in (256,1024,3488):
            j=SCHEDULE.index(t)
            d=z['rmse'][j]
            for w in (32,96):
                other=results[a,b,w]
                diff=abs(d[None]-other['rmse'])
                pick=np.argmin(diff,axis=0)
                ix=np.nonzero(diff.min(0)<=.005)[0]
                row=dict(a=a,b=b,narrow_updates=t,w=w,matched=len(ix),total=len(d))
                def append(label,x):
                    row[label]=x.mean() if len(x) else ''
                append('mean_wide_updates',np.asarray(SCHEDULE)[pick[ix]])
                for k in ('rmse','bad','other','waste','use'):
                    old=z[k][j,ix]
                    new=other[k][pick[ix],ix]
                    append('n_'+k,old)
                    append('w_'+k,new)
                    append('diff_'+k,abs(old-new))
                rows.append(row)
    table(out,'cross_match',rows)


def score(out):
    rows=[]
    results={}
    for a,b in WORLDS:
        for w in WIDTH:
            z=use(collect(out,a,b,w))
            results[a,b,w]=z
            for j,t in enumerate(SCHEDULE):
                row=dict(a_len=a,b_len=b,width=w,step=t,
                         products=t*128*(13+w)*w)
                row.update((k,x[j].mean()) for k,x in z.items())
                for k in ('bad','waste','use','loss','rmse'):
                    for pr in (10,50,90):
                        row[k+str(pr)]=np.percentile(z[k][j],pr)
                rows.append(row)
    table(out,'cross',rows)
    matches(out,results)
    tests=[]
    def units(x):
        return x.reshape(-1,2).mean(1)
    def v(d,w,k,t=256):
        return units(results[*WORLDS[d],w][k][SCHEDULE.index(t)])
    def delta(d,k):
        return v(d,96,k)-v(d,8,k)
    def ask(tag,z,c,op='>'):
        tests.append((tag,z,op,c))
    def pool(k):
        return np.mean([v(d,w,k,t) for d in range(3) for w in WIDTH
                       for t in (64,256,1024)],axis=0)
    ask('less',-delta(0,'bad'),.08)
    ask('more',delta(1,'bad'),.10)
    for i,t in enumerate((.05,.015)):
        ask('skill'+str(i),-delta(i,'rmse'),t)
    ask('drop',-delta(0,'wastepair'),.15)
    ask('rise',delta(1,'wastepair'),.15)
    for t in (16,4096):
        ask('peak_vs_'+str(t),v(1,96,'bad')-v(1,96,'bad',t),.10)
    ask('opposed',delta(2,'arb'),.10)
    ask('accuracy',pool('perr'),.025,'<')
    ask('improves',pool('berr')-pool('perr'),.025)
    ask('budget',v(0,96,'rmse',56)-v(0,8,'rmse',3488),.08)
    grade(out,'cross_tests',tests,KEYS[::2])
    table(out,'cross_forecast',[dict(metric=k,mean=pool(k).mean())
                                 for k in ('perr','berr','one','weak','add','fails')])


if __name__=='__main__':
    score(Path(sys.argv[1]))
