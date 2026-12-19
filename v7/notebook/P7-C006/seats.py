"""A common frontier menu and a separate repair of the two old fee plans."""
from pathlib import Path
import sys
from scipy.stats import beta,t
from audience import (np,inputs,primary,IDS,MAIN,B,F,N,R,SIZES,table,meanrow,audit,
                      BANK,variants)
from offers import prior,schedule

CLIENT=[1,6,24]
PICKS=[20,25,65]
PLAN=np.array([[0.,.46,.54],[0.,.25,.75],[1.,0.,0.]])
RATE=.002
P=.05/3
FIRST=3600
BLOCKS=384


def support(v):
    # Directed, unnormalized on purpose. No dividing by a random determinant.
    v=v[...,CLIENT]
    k=v[...,PICKS,:]
    a=np.cross(k[...,1,:]-k[...,0,:],k[...,2,:]-k[...,0,:])
    w=a.sum(axis=-1,keepdims=True)
    z=a/np.where(abs(w)<1.e-12,1.,w)
    gap=((k[...,:1,:]-v)*a[...,None,:]).sum(-1)
    assert abs(gap[...,PICKS]).max()<1.e-10
    others=np.setdiff1d(IDS,PICKS)
    bigger=np.setdiff1d(np.arange(72),PICKS)
    return a,gap,z,others,bigger


def vote(u):
    s=PLAN@u[...,PICKS,:][...,CLIENT]
    g=s-np.roll(s,1,axis=-2)
    assert abs(g.sum(axis=-2)).max()<1.e-9
    return g


def details(v):
    a,gap,w,idx,allidx=support(v)
    price=vote(v)
    den=a.sum(-1)
    safe=np.where(abs(den)<1.e-12,1.,den)
    majority=np.median(price,axis=-1)
    return dict(least=w.min(-1),excess=gap[...,idx].min(-1)/safe,
        expanded=gap[...,allidx].min(-1)/safe,
        face=((gap[...,idx].min(-1)>0)&(a.min(-1)>0)),
        full=((gap[...,allidx].min(-1)>0)&(a.min(-1)>0)),
        premium=majority.min(-1),cycle=(majority.min(-1)>RATE),
        endorsements=(price>RATE).sum((-2,-1)))


def study(work,first=FIRST,count=BLOCKS):
    terms=[]
    profiles=[]
    old=[]
    samples=[]
    stats=[]
    teachers=[]
    for n,ref in zip(SIZES,prior()):
        x=inputs(work,n,first,count)
        v=primary(x)
        stats.append(dict(size=n,n=count,**{j:x[j].sum() for j in BANK}))
        teachers.extend(audit(x,n))
        q=v.mean(0)
        jack=np.concatenate((q[None],(v.sum(0)-v)/(count-1)))
        byunit={}
        def claim(group,key,vec,target=0.,style='ordinary'):
            if style=='poly':
                estimate=vec[0]
                error=vec[1:].std()*np.sqrt(count-1)
            else:
                assert len(vec)==count
                byunit[key]=vec
                estimate=vec.mean()
                error=vec.std(ddof=1)/np.sqrt(count)
            if style=='exact':
                hits=int(vec.sum())
                lower=beta.ppf(P,hits,count-hits+1) if hits else 0.
            else:lower=estimate-t.isf(P,count-1)*error
            terms.append(dict(group=group,size=n,term=key,form=style,n=count,target=target,
                    value=estimate,error=error,lower=lower,meets=int(lower>target)))
        points=vote(v)
        for i in range(3):
            for j in range(3):
                if i!=j:
                    claim('menu',f'step{i}_{CLIENT[j]}',points[:,i,j],RATE)
        a,gap,w,idx,bigger=support(jack)
        for j in range(3):
            claim('face',f'weight_{j}',a[:,j],0.,'poly')
            k=PICKS[j]
            claim('face',f'repeat_{k}',x['pass0'].min(1)[:,k],.80,'exact')
        for h in idx:claim('face',f'outside_{h}',gap[:,h],0.,'poly')
        for h in PICKS:
            for j in CLIENT:byunit[f'actual{h}_{j}']=v[:,h,j]
        for name,p in [('main',v),*variants(x)]:
            profiles.append(dict(size=n,condition=name,**meanrow(details(p)),
                            **{'pooled_'+k:float(z) for k,z in details(p.mean(0)).items()}))
        for name,keys in [('exchange',[B,F,N]),('pivot',[R,F,N])]:
            d,fee,positions=schedule(ref[keys])
            cash=d@v[:,:,keys][:,MAIN]
            for repair in [0,1]:
                bill=fee.copy()
                if repair and n==12:bill[0]-=.005
                assert bill.sum()>0.
                net=cash-bill[:,None]
                votes=(net>0.).sum(-1)
                approved=(net.mean(0)>0.).sum(-1)>=2
                if repair:
                    for i in range(3):
                        for j in range(3):
                            if i!=j:claim('repair',f'{name}_{i}_{keys[j]}',net[:,i,j])
                old.append(dict(size=n,panel=name,repair=repair,total=bill.sum(),
                        support=(votes.min(-1)>=2).mean(),approved=int(approved.all()),
                        weakest=np.median(net.mean(0),axis=1).min()))
        samples.extend(dict(size=n,key=first+k,**{j:z[k] for j,z in byunit.items()}) for k in range(count))
        matrix=[dict(school=j,**{f'u{k}':q[j,k] for k in CLIENT}) for j in range(72)]
        table(work,f'seats_gains_{n}',matrix)
    for tag,r in [('terms',terms),('outcomes',profiles),('fee',old),
                  ('samples',samples),('banks',stats),('teachers',teachers)]:
        table(work,'seats_'+tag,r)
    print({group:sum(1-rec['meets'] for rec in terms if rec['group']==group)
           for group in ('menu','face','repair')})


if __name__=='__main__':
    study(Path(sys.argv[1]),*map(int,sys.argv[2:]))
