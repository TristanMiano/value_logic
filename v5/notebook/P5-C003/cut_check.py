"""Cross-check the conditional program against an explicit joint price table."""
from itertools import product
import numpy as np
from scipy.optimize import linprog


def minimum(c, eq, right, bounds=()):
    kw = {}
    if bounds:
        kw = {"A_ub": np.asarray([a for a,b in bounds]), "b_ub": [b for a,b in bounds]}
    res = linprog(c, A_eq=eq, b_eq=right, method="highs", **kw)
    assert res.success
    return res.fun


def trial(rng,n,k):
    cuts = np.arange(n*k).reshape(n,k)
    p = rng.dirichlet(np.ones(k), size=n).cumsum(1)
    p[:,-1]=1.
    # Include equal marginals as well as heterogeneous royalties.
    if rng.random()<.5:
        p[:]=np.arange(1,k+1)/k
    a = p.ravel()
    price = np.array(list(product(range(k),repeat=n)))
    table = (price[:,:,None] <= np.arange(k)).reshape(len(price),-1).astype(float)
    fees = np.diff(np.c_[np.zeros(n),p], axis=1)[0]
    pairs = []
    for _ in range(n*3):
        i,j = rng.choice(n,2,replace=False)
        x,y = cuts[i,rng.integers(k-1)], cuts[j,rng.integers(k-1)]
        pairs.append((x,y) if a[x]<=a[y] else (y,x))
    # Shortest paths and maximal violation for one arbitrary comparison.
    dist = np.minimum(a[:,None],1-a[None,:])
    for row in cuts:
        for i in row:
            for j in row:
                dist[i,j] = max(0,a[i]-a[j])
    for i,j in pairs:
        dist[i,j] = 0.
        dist[j,i] = a[j]-a[i]
    for z in range(len(a)):
        dist = np.minimum(dist,dist[:,[z]]+dist[[z],:])
    w = rng.dirichlet(np.ones(len(pairs)))
    cost = sum(weight*table[:,i]*(1-table[:,j]) for weight,(i,j) in zip(w,pairs))
    i,j=rng.choice(len(a),2,replace=False)
    full=minimum(-table[:,i]*(1-table[:,j]),table.T,a,[(cost,0.)])
    assert abs(full+dist[i,j]) < 1e-7

    # Random signed anchor objective and aggregate positive budget.
    omega = rng.standard_normal((k,len(a)))
    budget = rng.uniform(0,.08)
    pay = (omega[price[:,0]]*table).sum(axis=1)
    full = minimum(pay,table.T,a,[(cost,budget)])
    base=np.eye(k*(len(a)+len(pairs)))
    z = base[:k*len(a)].reshape(k,len(a),-1)
    excess = base[k*len(a):].reshape(k,len(pairs),-1)
    eq, right = list(z.sum(axis=0)), list(a)
    le = []
    for b in range(k):
        for row in cuts:
            eq.append(z[b,row[-1]])
            right.append(fees[b])
            for i,j in zip(row,row[1:]):
                le.append((z[b,i]-z[b,j],0.))
        for h,i in enumerate(cuts[0,:-1]):
            eq.append(z[b,i])
            right.append(fees[b]*int(b<=h))
        for e,(i,j) in enumerate(pairs):
            le.append((z[b,i]-z[b,j]-excess[b,e],0.))
    le.append((w@excess.sum(axis=0),budget))
    reduced = minimum(np.einsum("ab,abc->c",omega,z),eq,right,le)
    assert abs(full-reduced)<1e-7
    return abs(full-reduced)


if __name__=="__main__":
    rng=np.random.default_rng(153128)
    differences=[trial(rng,n,k) for n in range(3,6) for k in range(2,5) for _ in range(10)]
    print("instances",len(differences),"largest LP difference",max(differences))
