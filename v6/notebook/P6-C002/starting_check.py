"""Random decision trees and exact mechanisms for the two horizon effects."""
import numpy as np


def optimize(stop,probs,cost,bonus,cap):
    # Return choices at every real history, evaluate with separate routine.
    H=len(cost)
    policy=[None]*H
    v=stop[-1]
    for j in reversed(range(H)):
        y=(v.reshape(-1,2,2)*probs[j]).sum(2)+bonus[j]-cost[j]
        vals=np.column_stack([stop[j],y])
        policy[j]=vals.argmax(1)
        v=np.minimum(vals.max(1),cap)
    return policy,float(v[0])


def settle(policy,p,est,probs,cost):
    H=len(policy)
    v=p[H]*est[H]-.5*est[H]**2
    for j in reversed(range(H)):
        buy=(v.reshape(-1,2,2)*probs[j]).sum(2)-cost[j]
        v=np.column_stack([p[j]*est[j]-.5*est[j]**2,buy])[np.arange(len(p[j])),policy[j]]
    return float(v[0])


def test(rng,H,eps,delta):
    # Conditional on a fixed true bit each available observation is a noisy
    # channel. Two alternative questions at every history.
    p=[rng.uniform(.15,.85,1)]
    obs=[]
    for j in range(H):
        a=rng.uniform(.02,.98,(len(p[-1]),2))
        b=rng.uniform(.02,.98,a.shape)
        yes=p[-1][:,None]*a
        total=yes+(1-p[-1][:,None])*b
        o=np.stack([1-total,total],2)
        nxt=np.stack([p[-1][:,None]-yes,yes],2)/o
        assert np.allclose((o*nxt).sum(2),p[-1][:,None])
        p.append(nxt.ravel())
        obs.append(o)
    est=[np.clip(a+rng.uniform(-eps,eps,a.shape),0,1) for a in p]
    forecast=[]
    fees=[]
    bonus=[]
    gross=[]
    for j,o in enumerate(obs):
        a=np.clip(o[:,:,0]+rng.uniform(-delta,delta,o.shape[:2]),0,1)
        f=np.stack([a,1-a],2)
        forecast.append(f)
        y=est[j+1].reshape(-1,2,2)
        mean=(y*f).sum(2,keepdims=True)
        b=.5*((y-mean)**2*f).sum(2)
        actual=.5*((p[j+1].reshape(-1,2,2)-p[j][:,None,None])**2*o).sum(2)
        assert (abs(actual-b)<=np.sqrt(2*actual)*eps+.5*(eps**2+delta)+1.e-11).all()
        fees.append(rng.uniform(.4,2.,a.shape)*actual)
        bonus.append(b)
        gross.append(actual)
    zero=[0*y for y in p]
    free=[0*b for b in bonus]
    best,star=optimize([.5*y*y for y in p],obs,fees,free,.5)
    exact=settle(best,p,p,obs,fees)
    assert abs(star-exact)<1.e-12
    B=optimize(zero,obs,free,gross,.125)[1]
    assert abs(B-(optimize([.5*y*y for y in p],obs,free,free,.5)[1]-.5*p[0][0]**2))<1.e-12
    plan=optimize(zero,forecast,fees,bonus,.125)[0]
    loss=star-settle(plan,p,est,obs,fees)
    lim=eps*np.sqrt(H)+H*eps**2+1.25*H*delta+eps**2/2
    assert -1.e-12<=loss<=lim+1.e-12
    result=[loss/lim]
    for ref in [0,est[0][0],.5]:
        plan=optimize([.5*(y-ref)**2 for y in est],forecast,fees,free,.5)[0]
        loss=star-settle(plan,p,est,obs,fees)
        lim=H*delta+2*eps*np.sqrt(2*B+(p[0][0]-ref)**2)+1.5*eps**2
        assert -1.e-12<=loss<=lim+1.e-12
        result.append(loss/lim)
    return result


def walk(H):
    # Use square H so the stopping positions are exact integers in step units.
    w=1/(8*np.sqrt(H))
    stop=int(round(.25/w))
    x=np.arange(2*stop+1)-stop
    pi=np.zeros(len(x))
    pi[stop]=1
    count=0.
    for _ in range(H):
        count+=pi.sum()
        pi=.5*(np.roll(pi,1)+np.roll(pi,-1))
        pi[0]=pi[-1]=0.
    assert count>=.75*H
    eps=w/2
    excess=count*(w*w-(w-eps)**2)/4
    assert excess>=3*eps*np.sqrt(H)/128
    # Low hazard lower bound for every deterministic cap and hence mixtures.
    hazard=1/(2*H)
    fee=hazard/16
    cutoff=np.arange(H+1)
    low=fee*cutoff
    high=fee*((1-hazard)**cutoff-(1-hazard)**H)/hazard
    assert np.min(low+2*high)>=fee*H-1.e-10
    return count/H


if __name__=='__main__':
    g=np.random.default_rng(4477)
    res=np.array([test(g,g.integers(1,6),10**g.uniform(-4,-.7),
                       0 if g.random()<.4 else 10**g.uniform(-6,-1.1)) for _ in range(1200)])
    print('1200 trees, maximum fraction of stated bounds attained',res.max(0))
    print('active fractions',[walk(H) for H in [1,4,16,64,256,1024,4096]])
