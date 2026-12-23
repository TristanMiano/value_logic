"""Learning the private meaning of a public grade. Codex (GPT-6), P7-C013."""
from again import M,W,V,Path,sys,COST,MAPS,grade,profit,select,lottery,dump,exact,error_band,F
import numpy as np
PAIRS=np.array(np.triu_indices(4,1)).T

def group(w,x):
    # Infer three distinct levels separately. With four positive-mass
    # categories one pair will be merged. Do not identify it for the learner.
    a,b=PAIRS.T
    score=(x[:,:,a]-x[:,:,b])**2*(w[:,a]*w[:,b]/(w[:,a]+w[:,b]))[:,None,:]
    j=score.argmin(-1)
    u=PAIRS[j]
    same=(np.arange(4)[None,None,:,None]==u[:,:,None,:]).any(-1)
    mass=w[:,None,:]*same
    mean=(x*mass).sum(-1)/mass.sum(-1)
    local=np.where(same,mean[:,:,None],x)
    # The three learned clusters sorted by their estimated income.
    ids=(local>local.min(-1,keepdims=True))*1+(local==local.max(-1,keepdims=True))*1
    pooled=local.copy()
    audited=local.copy()
    for label in (0,1,2):
        matches=ids==label
        both=matches.all(1)
        detected=(both&(abs(x[:,0]-x[:,1])>.001)).any(-1)
        count=matches.sum(1)
        val=(x*matches).sum(1)/np.maximum(1,count)
        amt=w*(count>0)
        shared=((val*amt).sum(1)/amt.sum(1))[:,None,None]
        pooled=np.where(matches,shared,pooled)
        audited=np.where(matches&~detected[:,None,None],shared,audited)
    return ids,dict(raw=x,own=local,joint=pooled,test=audited)

def evaluate(n,w,x,truth):
    freq=np.broadcast_to(w[:,None,:],x.shape)
    z=grade(freq,x)[:,:-1]
    q=profit(z,freq,x)
    a=profit(z,np.broadcast_to(W,x.shape),np.broadcast_to(truth,x.shape))
    base=(q-COST*(MAPS.max(-1)>0)[None,:,None])
    priv=base.argmax(1)
    net=q-COST/2-base.max(1)[:,None,:]
    i,j,t,det=lottery(net)
    def pick(values):return t[:,None]*select(values,i)+(1-t[:,None])*select(values,j)
    yes=pick(net).min(1)>1e-12
    charge=pick(a).sum(1)-COST
    ind=(np.take_along_axis(a,priv[:,None,:],axis=1)[:,0]-COST*(priv!=0)).sum(1)
    income=np.where(yes,charge,ind)
    fees=z[:,:,:,0]
    solo=np.take_along_axis(fees,priv[:,None,:],axis=1)[:,0]
    good=(fees>.2).all(2)
    both=t*select(good,i)+(1-t)*select(good,j)
    rare=1-np.where(yes,both,(solo>.2).all(-1))
    visible=-np.expm1(np.sqrt(n)*np.log1p(-np.minimum(rare,1.-1.e-16)))
    # Directly maximize total, balancing estimated personal gains by
    # transfers. Check the actual income from the estimated common rule.
    whole=net.sum(-1)
    who=whole.argmax(1)
    balanced=np.where(whole.max(1)>1e-12,select(a,who).sum(-1)-COST,ind)
    return dict(err=((truth[None]-x)**2*W).sum(-1).mean(1),join=yes,pure=yes&(i==j),
                rare=rare,scale=rare*np.sqrt(n),visible=visible,net=income,
                gap=balanced-income,balanced=balanced,pooled=(who==4),
                implied=pick(net).min(1),both=(select(fees,i)>.25).all(1))

def run(dest):
    dest.mkdir(parents=True,exist_ok=True)
    rng=np.random.default_rng(137301)
    days=np.zeros((M,4))
    amount=np.zeros((M,4))
    rows=[]
    for n in (4096,65536):
        inc=n-int(days[0].sum())
        count=rng.multinomial(inc,W,size=M)
        days+=count
        amount+=rng.normal(size=count.shape)*.12*np.sqrt(count)
        assert np.all(days>0)
        out={}
        for change in ([False] if n==4096 else [False,True]):
            truth=V.copy()
            if change:truth[0,V[0]==.48]+=.03
            raw=truth[None]+(amount/days)[:,None,:]
            w=days/n
            ids,fits=group(w,raw)
            identified=(ids==np.array([[0,1,2,1],[0,1,1,2]])).all((1,2))
            for name,x in fits.items():
                values=evaluate(n,w,x,truth)
                values['correct']=identified
                out[change,name]=values
                for k,y in values.items():
                    assert np.isfinite(y).all()
                    rows.append([n,int(change),name,k,y.mean(),y.std(ddof=1)])
    dump(dest/'levels.csv',['n','change','fit','outcome','mean','sd'],rows)
    a,b,c=(out[False,k] for k in ('raw','own','joint'))
    d,e,f=(out[True,k] for k in ('own','joint','test'))
    tests=[('accuracy',n*(a['err']-b['err']),.010,2),
           ('weight',b['scale'],.08965,.12565),
           ('exposure',b['visible']-a['visible'],.075,2),
           ('profit',np.sqrt(n)*(a['net']-b['net']),.0008,2),
           ('agree',c['correct']&c['pure']&~b['pure']&(c['net']>b['net']),.98,2),
           ('distort',e['err']-d['err'],.00009,2),
           ('improve',f['net']-e['net'],.00004,2)]
    gate=[]
    for label,y,lo,hi in tests:
        l,h=(exact if y.dtype==bool else error_band)(y,.05/len(tests))
        gate.append([label,y.mean(),l,h,lo,hi,int(l>lo and h<hi)])
    dump(dest/'tests.csv',['test','mean','low','high','goal_low','goal_high','clear'],gate)
    dump(dest/'trials.csv',[k[0] for k in tests],np.stack([k[1] for k in tests],1))
    print((dest/'tests.csv').read_text())

if __name__=='__main__':
    run(Path(sys.argv[1]))
