"""Three direct payments, eight signs. Exact income and fixed-record optima."""
from delta import *
import itertools as it


@njit(**FAST)
def allocate(n,minimum,gap):
    # Greedily consume the capacity of each singleton, pair, and the whole set.
    b=minimum.copy()
    order=np.argsort(gap)
    for k in range(2,-1,-1):
        j=order[k]
        u,v=b[(j+1)%3],b[(j+2)%3]
        b[j]=min(n[j],4,6-u,6-v,7-u-v)
    return b


@njit(**FAST)
def records(role):
    n=np.zeros(3,np.int64)
    h=np.zeros(3,np.int64)
    for j in range(8):
        i=role[j]
        n[i]+=1
        h[i]+=(j>>i)&1
    return n,h


@njit(**FAST)
def table_for(role,gap):
    n,h=records(role)
    local=np.maximum(n-h,h)
    pareto=allocate(n,h,gap)
    overall=allocate(n,h*0,gap)
    # Consequence of separability (a single winning role with both signs
    # may absorb the low residual group).
    live=0
    for r in range(3):
        live+=n[r]>0
    assert sum(local)==8-(1<<(3-live))
    # Marginal shift from keeping one signal, greedy sign-based correction,
    # dominance, unrestricted, reversing all roles, and independent resampling.
    return h,local,pareto,overall,n-h,n


@njit(**FAST)
def extra(s,role,gap,record):
    # How far up this role's queue is record s?
    # Favor the original high signals if a low signal must still be assigned.
    who=role[s]
    high=(s>>who)&1
    before=0
    for i in range(8):
        if role[i]==who:
            b=(i>>who)&1
            if b>high or (b==high and i<s):
                before+=1
    return gap[who]*((before<record[who])-high)


@njit(**FAST)
def sign_table(scores):
    act=np.zeros(8,np.int64)
    role=np.zeros(8,np.int64)
    for i in range(8):
        price=-1.e90
        for j in range(4):
            r=(j+1)//2
            val=scores[j,(i>>r)&1]
            if val>price:
                act[i]=j
                role[i]=r
                price=val
    return act,role


def greedy_sign_swap(role):
    # Exhaust all local pair trades and check the result against counts.
    # Return labels of the incentive assigned to each actual ticket.
    menu=list(range(8))
    for _ in range(9):
        changed=False
        for k in range(3):
            for i in range(8):
                if i>>k&1:
                    continue
                j=i^(1<<k)
                if role[menu[i]]==k and role[menu[j]]!=k:
                    menu[i],menu[j]=menu[j],menu[i]
                    changed=True
        if not changed:
            return menu
    raise ValueError('More than eight improvements')


def audit():
    # A role's top action scores may be summarized by one score for each sign.
    # Enumerate every strict order and every weak order of gaps via small integers.
    seen=set()
    wins=0
    compare=0
    local_only=0
    strict=0
    # Independently enumerate all 3^8 possible assignments once.
    feasible={}
    for r in it.product(range(3),repeat=8):
        n,h=records(np.array(r,dtype=np.int64))
        feasible.setdefault(tuple(n),set()).add(tuple(h))
    for scores in it.permutations(range(6)):
        w=np.array(scores).reshape(3,2)
        v=np.vstack([w[0],w[1],w[1],w[2]])
        _,role=sign_table(v)
        n,h=records(role)
        menu=greedy_sign_swap(role)
        alt=role[menu]
        assert all(((i>>role[j])&1)>=((j>>role[j])&1) for i,j in enumerate(menu))
        _,actual=records(alt)
        assert np.array_equal(actual,np.maximum(h,n-h))
        # Closed-form prefix rule. Rank the two signs of each role, stopping
        # at the first repeated role. The possible gapped job is in that prefix.
        ranks=np.argsort(-w.ravel())
        order=[]
        minus=set()
        for literal in ranks:
            job=literal//2
            if job in order:
                break
            order.append(job)
            if literal%2==0:
                minus.add(job)
        prefix=order[:order.index(job)+1]
        protected=[a for a in prefix if a==job or a in minus]
        R=2**(3-len(order))
        seen.add(tuple(sorted(n)))
        if np.any(n-h>h):
            wins+=1
        for gap0 in it.product([1.,2.,3.],repeat=3):
            gap=np.array(gap0)
            z,b,p,m,_,_=table_for(role,gap)
            all_h=np.array(list(feasible[tuple(n)]))
            assert np.max(all_h@gap)==m@gap.astype(np.int64)
            assert np.max(all_h[(all_h>=h).all(axis=1)]@gap)==p@gap.astype(np.int64)
            assert np.array_equal(z,h)
            for counts in [b,p,m]:
                total=[extra(i,role,gap,counts) for i in range(8)]
                assert sum(total)==(counts-h)@gap
                if counts is not m:
                    assert min(total)>=0.
            assert (m-b)@gap==R*(gap[job]-min(gap[prefix]))
            assert (p-b)@gap==R*(gap[job]-min(gap[protected]))
            strict+=int((p-b)@gap>0.)
            local_only+=int((m-p)@gap>0.)
            compare+=1
    print('sizes',sorted(seen))
    print('orders with profitable correction',wins,'/720')
    print('unrestricted beats protected',local_only,'protected beats separate',strict,'of',compare)


if __name__=='__main__':
    audit()
