"""History prices when the right to refit is on the menu. Codex (GPT-6)."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys
import torch
import numpy as np
from pre import learner,weigh,OLD,BONUS,COST
from roles import repfit,loss,F,range_ok,dump
from first import exact

N=1024
G=32
SIZES=(64,512,4096,32768)
ALPHA=.05/8
PRICE=.00005
P=weigh(8,1/256)

def select(i,h,l,a,early,b):
    f,z,lev=repfit(l,P,b)
    stop=f.copy()
    stop[0]=0
    oracle=np.r_[b,np.full(255,OLD)]
    pay=a[0]>COST
    chosen=(f[0]>COST)
    ok=range_ok(f)*range_ok(z)
    keep=loss(z,P,oracle)-loss(f,P,oracle)
    veto=loss(f,P,oracle)-loss(stop,P,oracle)
    defender=pay and chosen and keep>PRICE and veto>PRICE
    base=dict(pay=pay,early=early[0]>COST,miss=np.min(a[1:])<=COST,
              change=(early[0]>COST and not pay),price=a[0],fitted=f[0],fitpay=chosen,
              h1=repfit(h,P,b)[2],h2=lev,keep=keep,veto=veto,both=defender,
              bounded=ok,defended_bound=defender and ok)
    rng=np.random.default_rng([133412,i,2])
    j=rng.integers(256,size=SIZES[-1])
    d=rng.uniform(0,F,size=SIZES[-1])
    earn=oracle[j]-d
    policies=np.array([f,z,stop,oracle,a])
    raw=(policies[:,j]>d)*earn
    u=np.clip(policies[:,j],0,F)
    integrated=u*(oracle[j]-.5*u)/F
    diff=[]
    for mode,receipts in [('trial',raw),('fee',integrated)]:
        for t in SIZES:
            q=receipts[:,:t].mean(axis=1)
            def_keep=q[0]>q[1]+PRICE
            def_stop=q[2]>q[0]+PRICE
            paid_instead=max(q[0],q[1])>q[3]+PRICE
            diff.append((mode,t,dict(
                buykeep=def_keep,buystop=def_stop,buyboth=def_keep and def_stop,
                paid_instead=paid_instead,retain_over_original=q[0]>q[4]+PRICE,
                h_keep=def_keep==(keep>PRICE),h_stop=def_stop==(veto>PRICE),
                earn_keep=def_keep*(keep-PRICE), earn_stop=def_stop*(veto-PRICE),
                triple=defender and def_keep and def_stop,
                failed=defender and not def_stop,
                oppose=not pay and def_keep)))
    return base,diff

def job(arg):
    torch.set_num_threads(1)
    w,q,start=arg
    keys=[([133412,i,0],[133412,i,1]) for i in range(start,start+G)]
    st,_,_=learner(keys,8,w,q,1/256,(1024,4096))
    def rows():
        for k in range(G):
            h,l,a=[x[k,::7] for x in st[4096]]
            yield start+k,select(start+k,h,l,a,st[1024][-1][k,::7],BONUS*q)
    return w,q,list(rows())

def run(dest,workers):
    dest.mkdir(exist_ok=True,parents=True)
    jobs=[(w,q,i) for i in range(0,N,G) for w in (6,32) for q in (0,1)]
    table={}
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for k,(w,q,part) in enumerate(pool.map(job,jobs)):
            for i,(base,app) in part:
                for mode,t,d in [('worker',0,base)]+app:
                    for name,v in d.items():
                        table.setdefault((w,q,mode,t,name),np.full(N,np.nan))[i]=v
            if k%4==3:
                print(i+1,flush=True)
    rows=[]
    for key,v in table.items():
        assert np.isfinite(v).all()
        rows.append([*key,v.mean(),v.std(ddof=1)])
    dump(dest/'means.csv',['width','bonus','method','dates','measure','mean','sd'],rows)
    def get(name,w=6,q=0,t=0):
        return table[(w,q,('trial' if t else 'worker'),t,name)].astype(bool)
    tests=[
        ('miss',get('miss'),'<',.01),
        ('bonus',get('pay',6,1)&get('pay',32,1),'>',.94),
        ('narrow',get('pay')&~get('pay',32),'>',.20),
        ('both',get('both'),'>',.18),
        ('triple',get('triple',t=32768),'>',.16),
        ('failed',get('failed',t=64),'>',.10),
        ('instead',get('paid_instead',t=32768),'<',.01),
        ('change',get('change'),'>',.25)]
    ans=[]
    for name,v,d,m in tests:
        l,h=exact(v,ALPHA)
        ans.append((name,int(v.sum()),N,v.mean(),l,h,d,m,int(l>m if d=='>' else h<m)))
    dump(dest/'gates.csv',['test','k','N','mean','lo','hi','dir','margin','clear'],ans)
    print((dest/'gates.csv').read_text())

if __name__=='__main__':
    run(Path(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 5)
