"""Developer checks and combined range statistics."""
from neural import *
from rangecheck import ranges


def evaluate(w,q,f,verify=False):
    b=Net(w,q,f).learn(False)
    old=prior_measure(b)
    match=same_inputs(b)
    # The negative-role comparison measures the actual pay signs at the old tariff.
    b.learn(True)
    a=audit(b,old)
    x=irrelevant(b)
    a.update(invariant=(x<.01).mean(),same=match.mean())
    if f.act=='relu' and q.basis=='product':
        rt=ranges(b,verify=verify)
        sw=conditions(b)
        e=rt['span']
        robust=rt['lamp_min']>.1001
        strict=rt['lamp_max']<-.1001
        work=rt['work']<.0499
        ready=(e<.0499)&work&old&match
        a.update(work=work.mean(),work_err=rt['work'].mean(),
                 usable=ready.mean(),strong=(ready & robust & sw).mean(),
                 classic=(work & (e<.0499) & robust).mean(),
                 any_switch=sw.mean())
        a.update(span=e.mean(),stable=(e<.0499).mean(),
             high=robust.mean(),low=strict.mean(),segments=rt['segments'].mean(),
             joint=((e<.0499)&robust&sw&old&match).mean(),
             neg=((e<.0499)&strict&old&match).mean(),
             range_paid=(robust&(e<.0499)).mean(),
             joint10=((e<.0999)&robust&sw&old&match).mean(),
             revenue=abs(rt['lamp_min']).mean())
    return b,a


if __name__=='__main__':
    import sys
    w=World(92930,32)
    name=sys.argv[1]
    if name=='more':
        jobs=[(Setup(),Fit(width=32,layers=d,tickets=lam,tune=.08,
                          pre=360,steps=t0,batch=64)) for t0 in [960,2700]
                          for d in [1,2] for lam in [1.,4.]]
    elif name=='control':
        f=Fit(width=32,layers=1,tickets=1.,tune=.1,steps=1200,pre=350)
        jobs=[(Setup(center=c,compare=comp,role=role),f)
               for c in ['one','zero'] for comp in ['regular','both'] for role in ['none','lamp']]
    elif name=='early':
        jobs=[(Setup(center=c),Fit(width=64,layers=d,tickets=1.,tune=.1,
                 warm=tic,pre=480,steps=900)) for c in ['one','zero']
                 for d in [1,2] for tic in [False,True]]
    else:
        jobs=[(Setup(),Fit(width=width,layers=d,tickets=1.,tune=.1,pre=480,steps=960))
                 for width in [16,32,64,128] for d in [1,2]]
    fields=['price','act','pass_all','span','stable','high','same','change','joint','joint10','range_paid']
    print(' '.join(fields),flush=True)
    for q,f in jobs:
        b,a=evaluate(w,q,f)
        print(q.center,q.role,q.compare,f.width,f.layers,f.tickets,f.steps,int(f.warm),
              ' '.join('%.3f'%a[k] for k in fields),flush=True)
