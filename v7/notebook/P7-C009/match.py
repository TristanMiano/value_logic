"""Match the amount of personal correction while changing how it is learned."""
from pathlib import Path
import sys
from itertools import combinations
import numpy as np
import torch
from news import fit, histories, test_cards, initial, forward, DIM, CUES, Q, benefit, design
from lesson import matrices, price, tensors, IND
from common import table, stamp, grade, check_finite
from pathway import cosine

WIDTH=(16,32,48,96)
UPDATES=(50,200,800)
PART=('all','first','second','read','sign')
K=5


def gram(h):
    z=h-h.mean(-2,keepdim=True)
    a=z@z.transpose(1,2)
    return torch.nn.functional.normalize(a.flatten(1))


def match(pre,cards,old,true,offer_details=False):
    """Bisect along five update directions on the original comparison."""
    theta=[x.double().requires_grad_() for x in pre]
    x0=price(theta,cards,0)[:,0,:]
    p=x0[:,1]
    g=torch.autograd.grad(p.sum(),theta)
    with torch.no_grad():
        n=len(p)
        y0=price(theta,cards,1)[:,1,:]
        # The question is whether halving the personal price amounts to
        # the same correction for the next official. No Y data in the step.
        gradients=[]
        for i,s in enumerate(g):
            z=torch.zeros_like(s)
            gradients.append(torch.stack([s,s if i//2==0 else z,
                                          s if i//2==1 else z,s if i//2==2 else z,
                                          s.sign()],1))
        norms=sum((s*a[:,None]).flatten(2).sum(-1) for s,a in zip(gradients,g))
        assert norms.min()>1e-15
        slope=[-p[:,None,None,None]*s/norms[...,None,None] for s in gradients]
        def after(r):
            return [(v[:,None]+r[...,None,None]*s).flatten(0,1)
                    for v,s in zip(theta,slope)]
        # Hold one informative comparison fixed. Include no feedback from Y.
        cue=cards[:,0,:,1].repeat_interleave(K,0)
        def delta(r):
            u=forward(after(r),cue)[0][...,0]
            val=(u[:,1]-u[:,0]).reshape(n,K)
            return (val-p[:,None]/2)*p[:,None].sign()
        l=torch.zeros((n,K),device=p.device,dtype=p.dtype)
        r=l+1.
        bracket=delta(r)<=0
        for _ in range(30):
            mid=.5*(l+r)
            pos=delta(mid)>0
            l=torch.where(pos,mid,l)
            r=torch.where(pos,r,mid)
        rate=.5*(l+r)
        actual=after(rate)
        mx=cards.repeat_interleave(K,0)
        x1=price(actual,mx,0).reshape(n,K,Q)
        y1=price(actual,mx,1)[:,1].reshape(n,K,Q)
        error=abs(x1[:,:,1]-p[:,None]*.5)
        ok=bracket&(error<1e-7)
        # Keep all buyers. A missed match counts as zero change for all methods.
        joint=ok.all(1)
        first=joint[:,None,None]
        x1=torch.where(first,x1,x0[:,None])
        y1=torch.where(first,y1,y0[:,None])
        xchange=x1-x0[:,None]
        ychange=y1-y0[:,None]
        dy=ychange[:,:,2:].mean(-1)
        dx=xchange[:,:,2:].mean(-1)
        gap=x1[:,:,2:].abs().mean(-1)-x0[:,None,2:].abs().mean(-1)
        # Measure regret at personal offers that can still help win.
        xi=old[:,1,0,::2]
        def early(params,c):
            a=forward(params,c)[0][...,0].reshape(-1,2,Q)
            return a[:,1]-a[:,0]
        def cost(a):
            return ((a.clamp(-.5,.5)-true[:,None,:]).square()*.5).mean(-1)
        cue=xi.reshape(n,-1,DIM)
        begin=early(theta,cue)
        end=early(actual,cue.repeat_interleave(K,0)).reshape(n,K,Q)
        end=torch.where(first,end,begin[:,None])
        change=cost(end)-cost(begin[:,None])
        # Early and late panels, both roles and both orders, before the lesson.
        h=forward(theta,old.reshape(n,-1,DIM))
        g1,g2=gram(h[1]),gram(h[2])
        w=theta[-2]
        info=dict(old=p,order=y0[:,2:].mean(-1),
                  angle=cosine(w[...,0],w[...,1]),
                  fitted=joint.double(),first_only=dy[:,1],
                  second_only=dy[:,2],total=dy[:,0],adaptive=dy[:,4],
                  frozen=dy[:,3],benefit=cost(begin[:,None])[:,0],
                  opposite=((dy[:,1]<0)&(dy[:,2]>0)).double(),
                  diverge=((dy[:,0]*dy[:,4])<0).double(),
                  cosine_correct=((cosine(w[...,0],w[...,1])>0)==(dy[:,0]<0)).double())
        for i,v in enumerate(PART):
            for name,val in [('ok',ok),('applied',rate),('transfer',dy),('direct',dx),
                             ('late',gap),('live',change),('equal',abs(ychange[:,:,2:]).mean(-1)),
                             ('reduced',(dy<0))]:
                info[v+'_'+name]=val[:,i].double()
        if offer_details:
            return info,begin,end[:,0],x1[:,0,1]
        return info,g1,g2,y0,begin


def block(keys,wi,steps,x,y,cards,old,true):
    data=[]
    for j in range(3):
        # Replicate shared training for the new keys at each stop.
        params=fit(keys,x[j],y[j],j,wi,steps=steps)
        data.append(match(params,cards,old,true))
    stats,g1,g2,y0,begin=zip(*data)
    pairs=tuple(combinations(range(3),2))
    def alignment(g):
        return sum((g[i]*g[j]).sum(-1) for i,j in pairs)/len(pairs)
    def disagreement(prices):
        def a(j):return prices[j].clamp(-.5,.5)
        return sum(abs(a(i)-a(j)).mean(-1) for i,j in pairs)/len(pairs)
    m={k:sum(item[k] for item in stats)/3 for k in stats[0]}
    m.update(cka1=alignment(g1),cka2=alignment(g2),demand=disagreement(y0),
             early=disagreement(begin))
    return {k:v.detach().cpu().numpy() for k,v in m.items()}


def run(out,start,n):
    torch.use_deterministic_algorithms(True)
    torch.backends.cuda.matmul.allow_tf32=False
    torch.set_num_threads(1)
    packs=[]
    for first in range(start,start+n,64):
        keys=np.arange(first,first+64)
        old=tensors(np.stack([test_cards(k)[IND[0]] for k in keys])).reshape(64,2,3,3,Q,DIM)
        cards=tensors(matrices(keys)[::len(IND)])
        data=[histories(keys,j) for j in range(3)]
        x,y=([a[k][:,[IND[0]]] for a in data] for k in (0,1))
        true=tensors(np.stack([.8*benefit(CUES,design(s)) for s in keys]))
        for i,w in enumerate(WIDTH):
            for j,steps in enumerate(UPDATES):
                packs.append(block(keys,w,steps,x,y,cards,old,true))
            print(first,w,flush=True)
    data={k:np.stack([d[k] for d in packs]).reshape(-1,len(WIDTH),len(UPDATES),64)
          .transpose(0,3,1,2).reshape(n,len(WIDTH),len(UPDATES)) for k in packs[0]}
    check_finite(*data.values())
    stamp(out,'match',**data)
    rows=[]
    for i,w in enumerate(WIDTH):
        for j,t in enumerate(UPDATES):
            rows.append(dict(width=w,steps=t,**{k:a[:,i,j].mean() for k,a in data.items()}))
    table(out,'match',rows)
    checks=[]
    def ask(name,metric,idx,sign,bound):
        checks.append((name,sign*data[metric][:,idx,1],'>',bound))
    ask('narrow','total',0,-1,.005)
    ask('wide','total',2,1,.0008)
    ask('low_first','first_only',0,-1,.018)
    ask('high_first','first_only',2,-1,.006)
    ask('high_second','second_only',2,1,.004)
    ask('dissent','opposite',2,1,.40)
    assert np.max(abs(data['frozen']))<1e-12
    grade(out,'match_tests',checks,np.arange(start,start+n))


if __name__=='__main__':
    run(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
