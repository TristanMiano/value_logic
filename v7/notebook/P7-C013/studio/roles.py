"""Matched training and intervention on learned judges. Codex (GPT-6).
Run as roles.py DEST. Use a few subprocesses to keep the memory load bounded.
"""
from concurrent.futures import ProcessPoolExecutor
import sys
from pathlib import Path
import torch
import numpy as np
from pre import learner,weigh,menu,OLD,BONUS,COST
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'ring'))
from first import dump,error_band

CONFIG={'many':(8,0.,1/256),'one':(1,0.,1/256),
        'more_empty':(8,0.,1/16),'bonus':(8,1.,1/256)}
GROUP=8
BLOCKS=64
STEPS=(128,1024,4096)
F=1.60

def key(b,x,y):
    return ([133401,b,x,0],[133401,b,y,1])

def repfit(A,p,b):
    # p has strictly positive entries, including at full coverage. Force a constant
    # into the SVD space explicitly. The only exception to OLD is the first case.
    q=np.sqrt(p)
    u=(A-p@A)*q[:,None]
    x,s,v=np.linalg.svd(u,full_matrices=False)
    basis=x[:,s>1e-8*max(1,s[0])]
    # Include the centered basis and an orthogonal unit constant.
    K=1+(basis@basis[0])/(q*q[0])
    h=K[0]*p[0]
    fit=OLD-(OLD-b)*p[0]*K
    constrained=fit-fit[0]*K/K[0]
    return fit,constrained,h

def cka(x,y,p):
    a=(x-p@x)*np.sqrt(p[:,None])
    b=(y-p@y)*np.sqrt(p[:,None])
    mag=np.linalg.norm(a.T@a)*np.linalg.norm(b.T@b)
    return np.linalg.norm(a.T@b)**2/mag if mag>1.e-18 else 0.

def loss(v,p,y):
    return np.dot(p,(np.clip(v,0,F)-y)**2)/(2*F)

def range_ok(v):
    return float(v.max()<F+1e-8 and v.min()>-1e-8)

def summary(n,b,p,h,l,f,ix,y,last):
    p2=weigh(n,.5)
    bid=f[:,0]
    # Remove example input. One entry for each pattern under the silent deployment.
    a=f[:,::7]
    x=h[:,::7]
    z=l[:,::7]
    truth=np.full(len(p),OLD)
    truth[0]=b
    oracle=OLD+(b-OLD)*np.maximum(0,1-menu(n).sum(axis=1))
    assert np.max(abs(oracle-truth))<1e-12
    out=dict(bid=bid.mean(),pay=(bid>COST).mean(),
             active_error=((a[:,1:]<=COST)@p[1:]).mean()/(1-p[0]),
             loss=np.mean([loss(j,p,truth) for j in a]))
    observed=(ix==0)
    count=observed.sum(axis=1)
    cell=(y*observed).sum(axis=1)/np.maximum(count,1)
    out.update(sample=count.mean(),untaught=(count==0).mean(),
               table_pay=(cell>COST).mean(),table_error=((cell>COST)!=(b>COST)).mean(),
               slope=(a[:,1:].mean(axis=1)-bid).mean())
    for mode,pairs in [('both',[(0,3),(1,2)]),('data',[(0,1),(2,3)]),('init',[(0,2),(1,3)])]:
        out['agree_empty_'+mode]=np.mean([(bid[i]>COST)==(bid[j]>COST) for i,j in pairs])
        out['agree_overall_'+mode]=np.mean([p@((a[i]>COST)==(a[j]>COST)) for i,j in pairs])
        for label,lay in [('first',x),('last',z)]:
            for qname,weight in [('work',p),('audit',p2)]:
                out[label+'_'+qname+'_'+mode]=np.mean([cka(lay[i],lay[j],weight) for i,j in pairs])
    if last:
        def details(i):
            first,_,g=repfit(x[i],p,b)
            fit,zero,h0=repfit(z[i],p,b)
            veto=fit.copy()
            veto[0]=0.
            keep=loss(zero,p,truth)-loss(fit,p,truth)
            stop=loss(fit,p,truth)-loss(veto,p,truth)
            valid=range_ok(fit)*range_ok(zero)
            if valid:
                assert abs(keep-fit[0]**2*p[0]/(2*F*h0))<1e-6
            paid=(bid[i]>COST)
            advocate=(paid and fit[0]>COST and keep>.00005 and stop>.00005)
            return dict(lev1=g,lev2=h0,fit1=first[0],fit2=fit[0],
                        pay1=float(first[0]>COST),pay2=float(fit[0]>COST),
                        score_fit=loss(fit,p,truth),score_forced=loss(zero,p,truth),
                        score_veto=loss(veto,p,truth),range_valid=valid,
                        keep=keep,veto=stop,defend=float(advocate),
                        bounded_defend=float(advocate)*valid,
                        zero2=float(z[i,0].max()==0),
                        dead_payer=float(z[i,0].max()==0 and paid))
        more=[details(i) for i in range(4)]
        out.update({k:np.mean([v[k] for v in more]) for k in more[0]})
    return out

def trial(job):
    torch.set_num_threads(1)
    label,w,start=job
    n,q,r=CONFIG[label]
    keys=[key(b,x,y) for b in range(start,start+GROUP) for x,y in [(0,0),(0,1),(1,0),(1,1)]]
    stages,ix,y=learner(keys,n,w,q,r,STEPS)
    out=[]
    for step,(h,l,a) in stages.items():
        for j in range(GROUP):
            sl=slice(j*4,j*4+4)
            d=summary(n,q*BONUS,weigh(n,r),h[sl],l[sl],a[sl],ix[sl,:step*64],
                      y[sl,:step*64],step==STEPS[-1])
            out.append((label,w,step,start+j,d))
    return out

def run(dest,processes=4):
    dest.mkdir(exist_ok=True,parents=True)
    jobs=[(label,w,j) for w in (6,32) for label in CONFIG
          if w==6 or label in ('many','bonus') for j in range(0,BLOCKS,GROUP)]
    dataset={}
    with ProcessPoolExecutor(max_workers=processes) as q:
        for info,results in zip(jobs,q.map(trial,jobs)):
            print(info,flush=True)
            for label,w,t,j,line in results:
                for k,v in line.items():
                    dataset.setdefault((label,w,t,k),np.zeros(BLOCKS))[j]=v
    means=[]
    for k,v in dataset.items():
        means.append([*k,v.mean(),v.std(ddof=1),v.min(),v.max()])
    dump(dest/'measures.csv',['world','width','step','metric','mean','sd','min','max'],means)
    def get(name='many',w=6,t=4096,metric='pay'):
        return dataset[(name,w,t,metric)]
    early=get(t=1024)
    tests=[('early',early,.65,2),('matched',early-get('one',t=1024),.45,2),
        ('frequency',early-get('more_empty',t=1024),.50,2),
        ('late',get(),.15,2),('needed',get(metric='active_error'),-2,.01),
        ('width',get()-get(w=32),.12,2),
        ('joint',get(metric='defend'),.10,2),
        ('bonus',.5*(get('bonus')+get('bonus',32)),.94,2)]
    summary=[]
    for label,v,l,h in tests:
        a,b=error_band(v,.05/len(tests))
        summary.append([label,v.mean(),a,b,l if l!=-2 else '',h if h!=2 else '',int(l<a and b<h)])
    dump(dest/'gates.csv',['test','average','low','high','min','max','pass'],summary)
    dump(dest/'paired.csv',[k[0] for k in tests],np.stack([x[1] for x in tests]).T)
    print((dest/'gates.csv').read_text())
if __name__=='__main__':
    run(Path(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 4)
