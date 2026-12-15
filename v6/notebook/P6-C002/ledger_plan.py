"""Integrate policy returns, including real fees and all verdicts."""
from ledger import *


def back(v,p):
    # Vectors of continuation payoffs, one per each of 12 results
    return (v.reshape(-1,3,4)*p.reshape(-1,3,4)).sum(2)


def recommend(here,later,p,mode):
    v=lambda a:.5*(a**2).mean((1,2))
    r=back(v(later),p)
    if mode=='plug':
        return r-v(here)[:,None]
    y=later.reshape(-1,3,4,2,here.shape[-1])
    if mode=='change':
        diff=y-here[:,None,None,:,:]
    elif mode=='center':
        mean=(y*p.reshape(-1,3,4,1,1)).sum(2,keepdims=True)
        diff=y-mean
    else:
        raise ValueError(mode)
    return .5*((diff**2).mean((3,4))*p.reshape(-1,3,4)).sum(2)


@torch.no_grad()
def paths(m,z,tasks=TEST,reset=False):
    real=[]
    est=[]
    h=m.source(tens(z)) if m else None
    for layer in range(3):
        y=fair(z,tasks)
        p=reference(z)[0] if layer<2 else None
        real.append((y,p))
        if m:
            claim=read(m,h,tasks)
            forecast=belief(m,h) if layer<2 else None
            est.append((claim,forecast))
        else:
            est.append((y,p))
        if layer==2:
            break
        z=reference(z)[1].ravel()
        if m:
            h=children(m,h)
            if reset:
                # Anchor with the network's own quote on the favorable grade and
                # parity job at the two extreme priors. Use its own post-lesson
                # quote in those units to return to a primitive state.
                rate=read(m,h,TEST[:1])[:,1,0]
                l,r=read(m,m.source(tens(np.array([-1.,1.]))),TEST[:1])[:,1,0]
                h=m.source(tens(2*np.clip((rate-l)/max(r-l,.001),0,1)-1))
    return real,est


def plan(law,fee,mode='center',myopic=False):
    decisions={}
    premium=0.
    for dep in [1,0]:
        u,p=law[dep]
        v,_=law[dep+1]
        offer=recommend(u,v,p,mode)
        immediate=offer-np.repeat(fee,12**dep,axis=0)
        val=immediate+(0 if myopic or dep==1 else back(premium,p))
        action=np.argmax(val,axis=1)
        premium=val.max(1).clip(min=0)
        action[premium<=1.e-14]=3
        decisions[dep]=(action,val,offer)
    return decisions


def evaluate(real,est,fee,choices):
    n=len(fee)
    # Baseline: a buyer with true old beliefs, no teaching observations.
    base=.5*(real[0][0]**2).mean((1,2))
    for dep in [2,1,0]:
        y,p=real[dep]
        a=est[dep][0]
        # payoff price=uniform[0,1], buy when price < predicted bid a.
        terminal=(a*(y-.5*a)).mean((1,2))
        if dep==2:
            val=terminal
            paid=took=np.zeros_like(val)
        else:
            c=np.repeat(fee,12**dep,axis=0)
            move=choices[dep][0]
            pick=lambda x,t:np.column_stack([x,t])[np.arange(len(t)),move]
            val=pick(back(val,p)-c,terminal)
            paid=pick(back(paid,p)+c,np.zeros_like(terminal))
            took=pick(back(took,p)+1,np.zeros_like(terminal))
    return val-base,paid,took


def comparison(real,est,fee,rule='center',myopic=False):
    best=plan(real,fee)
    learned=plan(est,fee,rule,myopic)
    end=lambda ref,dec:evaluate(real,ref,fee,dec)
    gain,amount,n=end(est,learned)
    star=end(real,best)[0]
    interim=end(real,learned)[0]
    booking=learned[0][0]
    right=best[0][0]
    return dict(gain=gain.mean(),star=star.mean(),plan=(star-interim).mean(),
                use=(interim-gain).mean(),spent=amount.mean(),number=n.mean(),
                repeat=n.mean()-(booking!=3).mean(),correct=(booking==right).mean(),
                want=(right!=3).mean(),stop=(booking==3).mean(),
                A=(booking==0).mean(),B=(booking==1).mean(),C=(booking==2).mean(),
                aerror=np.abs(best[0][2]-learned[0][2]).mean())


def pilot(m,seed=712):
    rng=np.random.default_rng(seed)
    z=rng.uniform(-1,1,640)
    fee=rng.uniform(.001,.018,(len(z),3))
    fee[:,2]*=.35
    real,est=paths(m,z)
    for key in ['plug','change','center','now','oracle','reset']:
        b=paths(m,z,reset=True)[1] if key=='reset' else (real if key=='oracle' else est)
        res=comparison(real,b,fee,key if key in ['plug','change'] else 'center',key=='now')
        print(key,*(round(res[k],6) for k in ('star','gain','plan','use','number','repeat','correct','C','aerror')))
    z=np.array([.5,-.5])
    r,e=paths(m,z)
    for rule in ['plug','change','center']:
        f=np.full((2,3),.01)
        print(rule,'actual',plan(e,f,rule)[0][0],'now',plan(e,f,rule,True)[0][0],
              'net',round(comparison(r,e,f,rule)['gain'],5),flush=True)


if __name__=='__main__':
    import sys
    seed,steps=map(int,sys.argv[1:])
    for d,truth in [(1,False),(8,False),(1,True)]:
        print(d,truth)
        m=train(seed,d,steps,truth=truth)
        pilot(m)
