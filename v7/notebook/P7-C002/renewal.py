"""Pay to ask one of two questions before each block of service decisions."""
from pathlib import Path
import sys

import numpy as np
from settlement import bill, display, force, projection, ridge

# high-price probability, change of conditional association, L fee, H fee, H clone
WORLDS={
    'base':       (.5,0.,.016,.016,1.),
    'high':       (.9,0.,.016,.016,1.),
    'restore':    (.5,0.,.016,.016,1.),
    'plus':       (.5,.18,.016,.016,1.),
    'minus':      (.5,-.18,.016,.016,1.),
    'copy':       (.5,-.18,.016,.016,.0005),
    'withdraw':   (.5,-.18,.016,.016,1.),
    'return':     (.5,.18,.016,.016,1.),
}
ACTIVE={'separate':(False,True,.98),'linked':(True,True,.98),
        'carry':(True,True,1.),'greedy':(True,False,.98),
        'earn':(True,True,.98), 'test':(True,True,.98), 'both':(True,True,.98),
        'score':(False,True,.98),
        'books':(True,True,.98),'ledger':(True,True,.98),
        'counts':(True,True,.98)}
BANDS=np.array([0.,.5])[:,None]
MASS=np.array([2/3,1/3])
TARGETS=np.array([0,2])
X=np.array([.20,.46,.80])


def gross(x):
    return np.maximum(x-BANDS,0.)**2-np.maximum(x-BANDS-.5,0.)**2


def act(v,x):
    # Expected payoff of threshold v on a price uniform in this half.
    f=2*np.minimum(np.maximum(v-BANDS,0.),.5)
    return gross(v)+(x-v)*f


def state(a):
    # rows low and high. Price within each half carries no more information.
    p=X+a*np.outer([-1.,1.],[1.,0.,-1.])
    yes=p[:,TARGETS].T
    q=np.stack(((p.sum(1)-yes)/2,yes),axis=-1)
    return p,np.stack([q,1-q])


def gain(v,h):
    # h has shape agent; v has shape (agent,review,band,answer).
    f=gross(v)@MASS-gross((v@MASS)[...,None])[...,0]
    return (1-h[:,None])*f[:,:,0]+h[:,None]*f[:,:,1]


def truth(law,h):
    return gain(law,np.array([h,h]))


def policy(v,p,law,h):
    # Exact counterfactual fork, compared to knowing the unconditional mean.
    f=act(v,law)@MASS
    m=law[:,0]@MASS
    base=gross(m[...,None])[...,0]
    no=act(p[:,None,None],m[...,None])[...,0]
    weight=np.array([1-h,h])
    return ((f-base[:,None])@weight,(no-base)@weight)


def priors(n,weight):
    who=np.tile([0,1],n)
    favored=(np.repeat(np.arange(n)%2,2)+who)%2
    # The favored answer initially predicts a stronger change, without
    # changing the implied unconditional rating.
    strong=favored[:,None]==np.arange(2)[None,:]
    yes=.5+np.where(strong,.42,.09)*np.array([-1.,1.])[None,:]
    yes=np.where(who[:,None]==1,1-yes,yes)
    prior=np.stack([.75-.5*yes,yes],axis=-1)
    n0=(weight/2)*np.broadcast_to(MASS,(2*n,2,2,2))
    return who,favored,n0,prior[:,:,None,:]*n0


def estimate(n,s,link,rng):
    if not link:
        n=n.sum(2,keepdims=True)
        s=s.sum(2,keepdims=True)
    v=s/n if rng is None else rng.beta(s,n-s)
    return v if link else np.repeat(v,2,axis=2)


def histories(seed,size,ph,x,batch):
    # All algorithms face the same latent drawings. Learners see only their
    # own purchased answers. No teacher has information other than the state.
    rng=np.random.default_rng(seed)
    slots=rng.choice(6,size=(size,batch),p=np.repeat([1-ph,ph],3)/3)
    price=(rng.random((size,batch))+(slots>=3))/2
    y=rng.random((size,batch))<x.ravel()[slots]
    y[1::2]=~y[1::2]
    return slots%3,price,y


def run(work,key,seed,n,blocks,batch,stages=None,weight=48.):
    link,sample,decay=ACTIVE[key]
    who,fav,n0,s0=priors(n,weight)
    size=2*n
    learned_n,learned_s=np.zeros_like(n0),np.zeros_like(s0)
    base=np.zeros((size,3))
    fit=key in ('books','ledger','counts')
    lost=np.zeros((size,2))
    account=key in ('earn','test','both')
    rr=np.zeros((size,2))
    trials=np.zeros_like(rr)
    tries=np.random.default_rng(seed+10000000)
    index=np.arange(size)
    t=0
    outputs=[]
    audit=np.zeros((len(WORLDS) if stages is None else len(stages),4))
    order=list(WORLDS) if stages is None else stages
    for j,stage in enumerate(order):
        ph,interaction,lo,hi,alt=WORLDS[stage]
        x,actual=state(interaction)
        costs=np.array([lo,min(alt,hi)])
        optimal=truth(actual,ph)-costs
        best=optimal.argmax(1)
        bound=optimal.max(1).clip(0)
        assert min(bound)>0
        law=actual[who]
        for before in range(blocks):
            ns=n0+learned_n
            ss=s0+(display(learned_n,learned_s) if account else learned_s)
            if fit:
                ns,ss=ridge(ns,ss,lost)
            v=estimate(ns,ss,link,None)
            p0=(1+base[:,1])/(2+base[:,0])
            hh=(1+base[:,2])/(2+base[:,0])
            bids=gain(v,hh)
            offer=gain(estimate(ns,ss,link,tries),hh) if sample else bids
            if key=='score':
                # Discounted sale-by-sale income advantages, with private priors
                # on each service, and the same separate thresholds for acting.
                prior_gain=gain(s0/n0,hh)
                strength=trials+weight
                bids=(rr+prior_gain*weight)/strength
                offer=bids+tries.normal(size=bids.shape)*.22/np.sqrt(strength)
            decide=lambda u:np.where((u>costs).any(1),(u-costs).argmax(1),2)
            greedy=decide(bids)
            take=decide(offer)
            purchased=take<2
            arm=take.clip(max=1)
            charge=costs[arm]*purchased
            intervention=(key in ('test','both','ledger') and t%8==0)
            if intervention:
                # Acceptance probability 0 or 1, no exact within-band price use.
                v[index,arm]=force(v[index,arm],hh)
            pp,no=policy(v,p0,law,ph)
            net=np.where(purchased,pp[index,arm],no)-charge
            info=optimal[who,arm]*purchased
            assert np.min(info-net)>-1.e-11
            records=histories(seed+t,size,ph,x,batch)
            label,c,y=records
            high=(c>=.5).astype(int)
            reply=(label==TARGETS[arm,None]).astype(int)
            offer_v=v[index[:,None],arm[:,None],high,reply]
            threshold=np.where(purchased[:,None],offer_v,p0[:,None])
            pay=(c<threshold)
            raw=(pay*(y-c)).mean(1)-charge
            same=(c<(X.mean()+(1-2*X.mean())*who[:,None]))
            observed=raw-(same*(y-c)).mean(1)
            data=np.array([fav,bids[:,0],bids[:,1],greedy,take,net,
                      info,observed,charge,best[who],bound[who],
                      (arm==1)*purchased*(alt<hi),pay.mean(1)])
            outputs.append(data.astype(np.float32))
            # Independent private stores. Price, own outcome and action are
            # public to the buyer, the purchased reply is private to that buyer.
            base*=decay
            base[:,0]+=batch
            base[:,1]+=y.sum(1)
            base[:,2]+=high.sum(1)
            learned_n*=decay
            learned_s*=decay
            if key=='score':
                # Both potential earnings at own current default and actual are known.
                counter=(c<p0[:,None])
                delta=((pay.astype(float)-counter)*(y-c)).sum(1)
                trials*=decay
                rr*=decay
                trials[index,arm]+=batch*purchased
                rr[index,arm]+=delta*purchased
            if account or fit:
                if intervention or key!='test':
                    cells=np.stack([((high==h)&(reply==b)).sum(1)
                        for h in (0,1) for b in (0,1)],axis=-1).reshape(size,2,2)
                    rows=(y&(high==1)).sum(1)
                    cols=(y&(reply==1)).sum(1)
                    rate=np.clip(2*(v[index,arm]-BANDS),0.,1.)
                    if fit:
                        counts=np.stack([((high==h)&(reply==b)&pay).sum(1)
                          for h in (0,1) for b in (0,1)],axis=-1).reshape(size,2,2)
                        if key=='counts':
                            counts[:]=0
                        gross_y=(pay&y).sum(1) if key!='counts' else np.zeros_like(rows)
                        missing,ss=projection(cells,rows,cols,y.sum(1),counts,gross_y)
                        k=np.where((cells>0).all((1,2)),1/(1./cells.clip(min=1)).sum((1,2)),0.)
                        audit[j]+=np.array([purchased.sum(),((k==0)&purchased).sum(),
                                          k@purchased,missing@purchased])
                        lost*=decay
                        lost[index,arm]+=missing*purchased
                        nn=cells
                    else:
                        nn,ss=bill(cells,rows,cols,y.sum(1),(pay&y).sum(1),rate)
                    mask=purchased[:,None,None]
                    if intervention:
                        # A check against inaccessible triples, outside learner updates.
                        assert np.allclose((ss[:,1,1]*purchased),
                                ((high==1)&(reply==1)&y).sum(1)*purchased)
                    learned_n[index,arm]+=nn*mask
                    learned_s[index,arm]+=ss*mask
            else:
                for h in (0,1):
                    for b in (0,1):
                        cell=(high==h)&(reply==b)&purchased[:,None]
                        learned_n[index,arm,h,b]+=cell.sum(1)
                        learned_s[index,arm,h,b]+=(cell&y).sum(1)
            t+=1
    data=np.stack(outputs).reshape(len(order),blocks,13,n,2)
    np.savez(work/f'renew_{key}_{seed}.npz',log=data,worlds=order,
             blocks=blocks,n=n,batch=batch,weight=weight,audit=audit)


if __name__=='__main__':
    run(Path(sys.argv[1]),sys.argv[2],*map(int,sys.argv[3:]))
