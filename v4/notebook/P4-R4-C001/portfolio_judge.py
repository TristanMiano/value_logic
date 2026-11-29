"""Transductive judging rules and how a verified case alters their warranted regret."""
from functools import cache
from itertools import combinations, product

import numpy as np
from scipy.optimize import linprog

from bird_challenges import sample
from docket_certificates import direct_bounds, replay


def solve(c,**kwargs):
    s=linprog(c,method="highs",**kwargs)
    if not s.success:
        raise RuntimeError(s.message)
    return s


def minimize_upper(a,b,*,simplex,tiebreak=None):
    """Minimize max_i (a[i] x+b[i]), then maximize a nominal payoff at that optimum."""
    rows,n=a.shape
    if not n:
        return float(np.max(b)),np.array([]),None
    box=[(0.,1.)]*n+[(None,None)]
    eq=np.array([[1.]*n+[0.]]) if simplex else None
    rhs=np.ones(1) if simplex else None
    s=solve(np.r_[np.zeros(n),1.],A_ub=np.column_stack((a,-np.ones(rows))),
            b_ub=-b,A_eq=eq,b_eq=rhs,bounds=box)
    x=s.x[:n]
    if tiebreak is not None:
        refined=solve(-tiebreak,A_ub=a,b_ub=s.fun-b+1e-8,
                      A_eq=np.ones((1,n)) if simplex else None,b_eq=rhs,bounds=box[:-1])
        x=refined.x
    assert abs(np.max(a@x+b)-s.fun)<1e-5
    return s.fun,x,-s.ineqlin.marginals


def free_value(votes,known,gold,predictive=None,*,patch_rivals=False):
    unseen=votes[~known].astype(float)
    missed=(votes[known]!=gold[known,None]).sum(axis=0)
    if patch_rivals:
        missed=np.zeros_like(missed)
    offset=unseen.sum(axis=0)-missed
    a=1.-2.*unseen.T
    direction=2.*predictive[~known]-1. if predictive is not None else None
    value,x,w=minimize_upper(a,offset,simplex=False,tiebreak=direction)
    policy=np.empty(len(gold),dtype=float)
    policy[known]=gold[known]
    policy[~known]=x
    if w is not None:
        support=unseen@w
        dual=np.minimum(support,1.-support).sum()-missed@w
        assert abs(dual-value)<1e-6
    return value,policy,w


def faithful_mix(votes,known,gold,pred):
    b=direct_bounds(votes,known,gold)
    nominal=(votes[known]==gold[known,None]).sum(axis=0)+np.where(
        votes[~known],pred[~known,None],1.-pred[~known,None]).sum(axis=0)
    v,w,_=minimize_upper(b.T,np.zeros(b.shape[1]),simplex=True,tiebreak=nominal)
    return v,votes@w


def one_hot():
    v=np.eye(3,dtype=bool)
    k=np.zeros(3,dtype=bool)
    g=np.zeros(3,dtype=bool)
    r,x,w=free_value(v,k,g)
    v_mix,_=faithful_mix(v,k,g,np.full(3,.5))
    assert np.isclose(direct_bounds(v,k,g).max(axis=1).min(),2)
    assert np.isclose(v_mix,4/3) and np.isclose(r,1)
    for size in (1,2,3):
        for subset in combinations(range(3),size):
            ys=k.copy()
            ys[list(subset)]=True
            after=[]
            for z in product((0,1),repeat=size):
                g[list(subset)]=z
                after.append(free_value(v,ys,g)[0])
            assert np.isclose(r-max(after),0. if size==1 else 1.)
    @cache
    def optimal(state,depth,fee):
        labels=np.array(state)
        seen=labels>=0
        now=free_value(v,seen,labels==1)[0]
        if not depth:
            return now
        branches=[]
        for i in np.flatnonzero(~seen):
            nxt=[]
            for y in (0,1):
                child=labels.copy()
                child[i]=y
                nxt.append(optimal(tuple(child),depth-1,fee))
            branches.append(fee+max(nxt))
        return min([now,*branches])
    print("one-hot pure, mixed, free",2,v_mix,r)
    for f in (.2,.4,.5,.6):
        print("fee and optimal net regret at depths 0/1/2/3",f,
              [optimal((-1,-1,-1),d,f) for d in range(4)])


def measured(gold,action):
    return np.where(gold,action,1.-action).sum()


def on_birds():
    named,gold=sample()
    gold=gold.astype(bool)
    votes=np.column_stack((named,named.mean(axis=1)>.5))
    best=(votes==gold[:,None]).sum(axis=0).max()
    rng=np.random.default_rng(429566)
    trace,order=replay(votes,gold,rng.permutation(len(votes)),"certificate",include_order=True)
    k=np.zeros(len(gold),dtype=bool)
    current=votes.shape[1]-1
    installs=[]
    for budget in range(len(gold)+1):
        correct=(votes[k]==gold[k,None]).sum(axis=0)
        raw=(correct-correct.max())*np.log(.85/.15)
        weight=np.exp(raw)
        pred=.15+.7*(votes@(weight/weight.sum()))
        nominal=correct+np.where(votes[~k],pred[~k,None],1.-pred[~k,None]).sum(axis=0)
        b=direct_bounds(votes,k,gold)
        safe=np.flatnonzero(b[:,current]<0)
        if len(safe):
            j=safe[nominal[safe].argmax()]
            installs.append((budget,current,j,-b[j,current]))
            current=j
        if budget in (0,6,12,18,36,54,64):
            m,mixed=faithful_mix(votes,k,gold,pred)
            r,free,w=free_value(votes,k,gold,pred)
            print("budget, strict-safe incumbent actual/upper, pure actual/upper, mixed actual/upper, free actual/upper",
                  budget,int(best-measured(gold,votes[:,current])),b[current].max(),
                  *trace[budget,::-1],round(best-measured(gold,mixed),4),round(m,4),
                  round(best-measured(gold,free),4),round(r,4))
            for change_rivals in (False,True):
                unseen=votes[~k]
                gap=np.count_nonzero(unseen[:,:,None]!=unseen[:,None,:],axis=0)
                missed=(votes[k]!=gold[k,None]).sum(axis=0)
                if not change_rivals:
                    gap-=missed[None,:]
                patched_best=best if not change_rivals else (k.sum()+(unseen==gold[~k,None]).sum(axis=0).max())
                remaining_nominal=nominal-correct
                rr=gap.max(axis=1)
                tied=np.flatnonzero(rr==rr.min())
                j=tied[remaining_nominal[tied].argmax()]
                mv,wx,_=minimize_upper(gap.T,np.zeros(len(rr)),simplex=True,tiebreak=remaining_nominal)
                mix_action=votes@wx
                mix_action[k]=gold[k]
                pure_action=votes[:,j].copy()
                pure_action[k]=gold[k]
                fv,fx,_=free_value(votes,k,gold,pred,patch_rivals=change_rivals)
                print("all deployed rules can use known labels; also allow same repair to competitors",
                      change_rivals,"pure/mixed/free actual and upper",
                      patched_best-measured(gold,pure_action),rr.min(),
                      round(patched_best-measured(gold,mix_action),3),round(mv,3),
                      round(patched_best-measured(gold,fx),3),round(fv,3))
            # Check the full range after either label, regardless of the actual outcome.
            after=[]
            for i in np.flatnonzero(~k):
                next_k=k.copy()
                next_k[i]=True
                values=[]
                for y in (False,True):
                    next_g=gold.copy()
                    next_g[i]=y
                    values.append(free_value(votes,next_k,next_g)[0])
                after.append((r-max(values),r-min(values),i))
            print("best single guaranteed and possible tightening; cases with no guaranteed tightening",
                  max(after),np.count_nonzero(np.array(after)[:,0]<1e-7),"/",len(after))
        if budget<len(gold):
            k[order[budget]]=True
    print("strict improvements (known labels, old reader, new reader, certified gain)",installs)


if __name__=="__main__":
    one_hot()
    on_birds()
