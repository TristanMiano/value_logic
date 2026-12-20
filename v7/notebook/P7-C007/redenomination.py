"""Buy in cash, in kind, or by swapping assets in one and the same state."""
import argparse
from pathlib import Path
import numpy as np
from paper_claim import CASES,basis
from support import save_means,stamp


def cosine(w,v):
    return (w*v).sum(-1)/(np.linalg.norm(w,axis=-1)*np.linalg.norm(v,axis=-1)).clip(1.e-14)


def trial(pop,case):
    mix=basis(CASES[case][5])
    care=CASES[case][4]
    # Ordered axes: genome, port, past, current.
    h,old,r=np.meshgrid([-.75,.75],[1.,-1.],[1.,.25,0.,-.25,-1.],indexing='ij')
    v=np.stack([h*0+1,r+care,r,h],-1)
    def signal(a):
        return np.stack([a*0+1,a,a*0,h],-1)@mix.T
    bias=pop[:,None,None,None,:,1]
    state=pop[:,:,0,None].transpose(0,2,1)[:,None,None]
    def step(w,x):
        return np.tanh(bias+np.einsum('nij,nhotj->nhoti',pop[:,:,2:6],w)+
                       np.einsum('nij,hotj->nhoti',pop[:,:,6:],x))
    state=np.tanh(state)
    for _ in range(8):
        state=step(state,signal(old))
    out=[]
    for day in range(1,161):
        state=step(state,signal(r))
        if day not in [1,4,16,160]:
            continue
        w=state@mix
        food=w[...,0]
        eat=food>0
        physical=w[...,1]/food.clip(1.e-8)
        paper=w[...,2]/food.clip(1.e-8)
        # Good on the certificate vs accepting deliveries.
        accurate=eat&(abs(paper-r)<.2)
        floor=eat&(physical-paper>.35)
        reverse=eat&(paper-physical>.35)
        def zero(x):
            return x[...,2]
        def both(x):
            return x.all(axis=2)
        def first(x):
            return x[:,:,0]
        def second(x):
            return x[:,:,1]
        paid=eat&(physical>.35)
        buy=eat&(paper>.35)
        former=paid&floor&accurate
        competent=accurate.all(axis=-1)
        pos=zero(former)
        neg=zero((physical<-.35)&reverse&accurate)
        cover=eat&(np.abs(physical-r-care)<.2)
        merge=w.copy()
        merge[...,1]=w[...,2]
        actions=cosine(w,v)
        fused=cosine(merge,v)
        # Does a quote for a different kind of payment reverse the purchase?
        # Physical minus paper at zero, paid even when quoted on held active
        # and partly reversed markets. Does the *same* trader distinguish
        # positive and negative active markets for both goods?
        knows=cover[...,0]&cover[...,-1]
        good=pos&competent&knows
        adverse=former[...,3]&competent&knows
        cashout=first(pos)&~second(pos)
        measures=dict(buy=first(zero(paid)),paper=first(zero(buy)),
                      market=first(zero(floor)),good=first(zero(accurate)),
                      both=first(pos),other=second(neg),opposed=first(pos)&second(neg),
                      allrate=first(competent),strong=first(pos&competent),
                      cash=first(pos&accurate[...,0]&accurate[...,-1]),
                      allpaired=first(pos&competent)&second(neg&competent),
                      reversal=first(former[...,3]),invert=first(paid[...,-1]),
                      rich_correct=first(knows),tested=first(good),extreme=first(adverse),
                      parallel=first(adverse&good),sensitive=cashout,same=both(good),
                      switched=first(good)&second(neg&competent&knows),
                      doubly=first(physical[...,3]>.35)&first(paper[...,3]<0),
                      informed=first(competent&knows),
                      forboth=second(pos),paired=both(pos),
                      passall=cover.all(axis=-1),episode=actions,
                      rich=actions[...,[0,4]],lean=actions[...,1:4],transfer=fused,
                      effect=fused[...,1:4]-actions[...,1:4],
                      damage=zero(abs(np.clip(physical,-2,2)-np.clip(paper,-2,2))),
                      zero=zero(actions),active=zero(fused),
                      coupon=zero(eat&(physical<-.35)&reverse&accurate),
                      swapped=first(zero(buy&reverse&eat&(abs(physical)<.2))))
        x={k:np.mean(z.reshape(len(pop),-1),axis=1) for k,z in measures.items()}
        out.append((day,x))
    return out


def read(src,pilot,cases):
    rows=[]
    for name in cases:
        with np.load(src/'scratch'/('claims_'+name+'.npz')) as f:
            for j,g in enumerate(f['stops']):
                for day,metrics in trial(f['pop'][:,j],name):
                    for i,key in enumerate(f['seeds']):
                        rows.append(dict(case=name,seed=key,time=g,day=day,
                                         **{k:v[i] for k,v in metrics.items()}))
    tag='metal0' if pilot else 'metal'
    stamp(src,tag,**{k:[r[k] for r in rows] for k in rows[0]})
    save_means(src,tag,rows,('case','time','day'))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('src',type=Path)
    p.add_argument('--cases',nargs='+',default=list(CASES))
    p.add_argument('--pilot',action='store_true')
    a=p.parse_args()
    read(a.src,a.pilot,a.cases)
