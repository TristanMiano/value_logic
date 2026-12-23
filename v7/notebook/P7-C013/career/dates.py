"""Growing practical histories, compressed at dates of full substitution.
Codex (GPT-6), P7-C013. See plan.md. No other days are informative.
"""
import sys
from pathlib import Path
import math
import numpy as np
from scipy.special import expit,ndtr
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'ring'))
from first import dump,error_band,exact

N=8192
T=4096
H=np.array([-1.,1.])[:,None]
COST=.04
WRONG=.20
MARKS=(8,64,512,T)
MODES=['free','once','scheduled','responsive','both','next','constant','always']

def exceptions(r,n,total):
    ks=np.empty((n,total),dtype=np.int32)
    k=np.arange(4,40)
    d=np.array([math.ceil(2**int(j)/math.sqrt(j)) for j in k],dtype='int64')
    counts=r.binomial(d,2.**(-k),size=(n,len(d)))
    for row in range(0,n,256):
        size=min(n-row,256)
        amount=total+32
        u=2*np.sqrt(39.)+np.cumsum(r.exponential(size=(size,amount)),axis=1)
        j=np.ceil((u/2)**2).astype('int32')
        accept=r.random(size=u.shape)<(1+np.sqrt(1-1/j))/2
        for a in range(size):
            early=np.repeat(k,counts[row+a])
            late=j[a,accept[a]]
            assert len(early)+len(late)>=total
            ks[row+a]=np.concatenate([early,late])[:total]
    return ks

def boundary(t):
    return np.log1p(t)+2*np.log1p(np.log1p(t))

def one_step(odds,f=COST):
    prior=expit(odds)
    errors=prior*ndtr(-1-odds/2)+(1-prior)*ndtr(-1+odds/2)
    return WRONG*(expit(-abs(odds))-errors)>f

def run(dest):
    dest.mkdir(exist_ok=True,parents=True)
    r=np.random.default_rng(132902)
    stage=np.ascontiguousarray(exceptions(r,N,T).T)
    raw=np.zeros((len(MODES),2,N))
    money=np.zeros_like(raw)
    count=np.zeros_like(raw)
    info=np.zeros(N)
    late=np.ones((2,N),bool)
    hist=[]
    rows=[]
    for t,k in enumerate(stage,1):
        exact_z=r.standard_normal(N)
        tie=r.random(N)<.5
        wrong=np.where(raw==0,tie,raw>0)!=(H>0)
        if t>1024:
            late&=wrong[0]
        count+=wrong
        b=boundary(t)
        positive=2*(H+exact_z)
        noisy=2*(H/k+exact_z/np.sqrt(k))
        # A common standard innovation pairs the conditional alternatives.
        info+=1/k
        raw[0]+=noisy
        for l in (1,2,3,4,5,6,7):
            if l==1:pay=t==1
            elif l==2:pay=money[l]<2*b
            elif l in (3,4):pay=abs(raw[l])<b
            elif l==5:pay=one_step(raw[l])
            elif l==6:pay=False
            else:pay=True
            money[l]+=pay
            raw[l]+=np.where(pay,positive,noisy if l==4 else 0.)
        if t not in MARKS:continue
        after=np.where(raw==0,r.random(N)<.5,raw>0)
        error=after!=(H>0)
        over=raw>np.log(3)
        loss=WRONG*count+COST*money
        for policy,j in zip(MODES,range(len(MODES))):
            for h,label in enumerate(('means','end')):
                rows.append([t,policy,label,count[j,h].mean(),money[j,h].mean(),
                             loss[j,h].mean(),error[j,h].mean(),over[j,h].mean()])
        hist.append([t,k.mean(),*np.percentile(k,[5,50,95]),info.mean(),
                     ndtr(-np.sqrt(info)).mean(),error[0].mean()])
    dump(dest/'returns.csv',['exceptions','policy','world','mistakes','reports','regret',
                             'final_error','pay30'],rows)
    dump(dest/'stages.csv',['exceptions','mean_uses','q05','q50','q95','information',
                            'forecast','observed'],hist)
    tests=[
      ('final',error[0,0],.13,1.1,exact),
      ('late+',late[0],.12,1.1,exact),
      ('late-',late[1],.12,1.1,exact),
      ('likelihood',error[0].mean(0)-ndtr(-np.sqrt(info)),-.025,.025,error_band),
      ('price',(money[3]-.37*money[2]).mean(0),-1e6,0,error_band),
      ('mistakes',count[3].mean(0),-1e6,1.8,error_band),
      ('savings',(loss[2]-loss[3]).mean(0),.50,1e6,error_band),
      ('one look',error[5].mean(0),.05,1.1,error_band)]
    stats=[]
    for key,x,a,b,method in tests:
        lo,hi=method(x,.05/len(tests))
        stats.append([key,x.mean(),lo,hi,a if a>-1e6 else '',b if b not in (1.1,1e6) else '',int(a<lo and hi<b)])
    dump(dest/'tests.csv',['target','estimate','low','high','min','max','pass'],stats)
    print((dest/'tests.csv').read_text())
    print((dest/'stages.csv').read_text())
    print('\n'.join((dest/'returns.csv').read_text().splitlines()[-16:]))
if __name__=='__main__':run(Path(sys.argv[1]))
