"""P7-C014. Run python trial.py DEST [jobs]. See plan.md.
Exact conditional expectations plus 32 target pairs with realized offers per history.
"""
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import csv
import sys

import numpy as np
from numba import njit
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
from scipy.stats import t

AGES = [.7, 1.1, 2*np.log(2), 1.5*np.log(3), 2., 2.5, 3., 5.]
SHARES = [0., .5, 1.]
N = 4096
J = 384
M = 32
COUNT = 128
COL = ('use_a use_b same different optimal_test overlap '
       'sampled_disagreement first_gain second_gain both_retain neither_retain '
       'mean_retain_a mean_retain_b '
       'h0 h1 h2 h3 h4 bought_vs_kept').split()


def distinct(rng,n,shape):
    a,b = rng.integers(0,n,size=shape),rng.integers(0,n-1,size=shape)
    return a,b+(a<=b)


def tape(rng,n,tmax):
    count = rng.poisson(tmax*(n-1)*.5)
    a,b = distinct(rng,n,count)
    return np.minimum(a,b),np.maximum(a,b),rng.uniform(0,tmax,count),rng.random(count)


def network(n,tapes,age,s):
    starts,ends = [],[]
    for i,(a,b,t,u) in enumerate(tapes):
        pick = (t<=age) & ((u<s) if i==0 else (u>=s))
        starts.append(a[pick])
        ends.append(b[pick])
    a,b = np.concatenate(starts),np.concatenate(ends)
    graph = csr_matrix((np.ones(2*len(a),dtype=np.int32),
                       (np.r_[a,b],np.r_[b,a])),shape=(n,n))
    graph.data[:] = 1
    return graph, connected_components(graph,directed=False,return_labels=True)[1]


def classes(P,Q):
    n = len(P)
    i,j = np.bincount(P)/n,np.bincount(Q)/n
    rows,counts = np.unique(P.astype(np.int64)*n+Q,return_counts=True)
    o = counts/n
    a,b = i[rows//n],j[rows%n]
    k = o*(1-a-b+o)
    base = (i*i*(1-i)).sum()+(j*j*(1-j)).sum()
    same = (base-2*(o@k))*n/(n-1)
    diff = (base-2*((n*a*b-o)@k)/(n-1))*n/(n-1)
    accuracy = .5+.5*n/(n-1)*np.maximum(o-a*b,0).sum()
    jmax = (i.argmax()*n+j.argmax())
    overlap = o[rows==jmax].sum()
    assert abs((diff-same)-2*(n/(n-1))**2*((o-a*b)@k))<1e-10
    return [i@i,j@j,same,diff,accuracy,overlap]


@njit
def residual(head,indices,reverse,a,b,cap):
    # Find disjoint routes and the cut by integer unit flow, capped at cap.
    # Both orientations start available. Canceling an arc increases its reverse.
    n = len(head)-1
    parent = np.empty(n,np.int32)
    queue = np.empty(n,np.int32)
    left = np.ones(len(indices),np.int8)
    for d in range(cap):
        parent.fill(-1)
        parent[a] = -2
        queue[0] = a
        end = 1
        for k in range(n):
            if k==end or parent[b]!=-1:
                break
            v = queue[k]
            for pos in range(head[v],head[v+1]):
                to = indices[pos]
                if left[pos]>0 and parent[to]==-1:
                    queue[end]=to
                    end+=1
                    parent[to]=pos
        if parent[b] == -1:
            return d,parent!=-1
        node = b
        while node!=a:
            pos = parent[node]
            left[pos]-=1
            left[reverse[pos]]+=1
            node = indices[reverse[pos]]
    return cap,parent!=-1


@njit
def restore(head,indices,a,b,side):
    # Explicitly suppress all crossing edges. Re-evaluate a starting item at a.
    n = len(head)-1
    found = np.zeros(n,np.bool_)
    nodes = np.empty(n,np.int32)
    found[a] = True
    nodes[0] = a
    end = 1
    cut = 0
    for k in range(n):
        if k==end:
            break
        x = nodes[k]
        for r in range(head[x],head[x+1]):
            y = indices[r]
            if side[y]!=side[x]:
                cut += 1
            elif not found[y]:
                nodes[end] = y
                end += 1
                found[y] = True
    return cut,int(found[a]),int(found[b])


def reverse_edges(graph):
    rev = graph.copy()
    rev.data = np.arange(len(graph.indices),dtype=np.int32)
    rev = rev.T.tocsr()
    assert np.array_equal(rev.indices,graph.indices)
    return rev.data


def challenges(graph,P,a,b):
    rev = reverse_edges(graph)
    costs = np.zeros(len(a),int)
    opposed = 0
    for l,(x,y) in enumerate(zip(a,b)):
        if P[x]!=P[y]:
            continue
        d,side = residual(graph.indptr,graph.indices,rev,x,y,5)
        assert d>0
        costs[l] = d
        if d<=4:
            cut,now_a,now_b = restore(graph.indptr,graph.indices,x,y,side)
            assert cut==d
            paid_a = 1-now_a>.5
            paid_b = 1-now_b>.5
            assert paid_b and not paid_a
            opposed+=1
    return [*(1-.5*(costs[:,None]>np.arange(5)).mean(0)),opposed/len(a)]


def act(P,goals,i,j,fee):
    group = P[goals,None]
    x,y = (P[i]==group).astype(float),(P[j]==group).astype(float)
    choice = x-y>fee
    value = np.where(choice,x-fee,y)
    # Improvement over using the fee alone with purchase if there is a rebate.
    return choice, (value-np.where(fee<0,x-fee,y)).mean()


def run(index):
    rng = np.random.default_rng([140101,index])
    tapes = [tape(rng,N,5) for _ in range(2)]
    a,b = distinct(rng,N,M)
    i,j = distinct(rng,N,(M,COUNT))
    fee = rng.uniform(-1,1,i.shape)
    out = np.empty((len(SHARES),len(AGES),len(COL)))
    prev_a = np.full(M,1/N)
    prev_b = np.full((len(SHARES),M),1/N)
    last_accuracy = np.ones(len(SHARES))
    for l,age in enumerate(AGES):
        graph,P = network(N,tapes,age,1.)
        ac,av = act(P,a,i,j,fee)
        use_a = np.bincount(P)[P[a]]/N
        ra = use_a-prev_a
        prev_a = use_a
        for h,s in enumerate(SHARES):
            Q = P if s==1 else network(N,tapes,age,s)[1]
            bc,bv = act(Q,b,i,j,fee)
            rates = classes(P,Q)
            use_b = np.bincount(Q)[Q[b]]/N
            rb = use_b-prev_b[h]
            assert min(ra.min(),rb.min())>=0
            prev_b[h] = use_b
            assert rates[4]<=last_accuracy[h]+1.e-10
            last_accuracy[h] = rates[4]
            rows = [(ac!=bc).mean(),av,bv,((ra>.05)&(rb>.05)).mean(),
                    ((ra<=.05)&(rb<=.05)).mean(),ra.mean(),rb.mean()]
            rescue = challenges(graph,P,a,b) if s==1 else [np.nan]*6
            if s==1:
                assert abs(rates[4]-(1-.5*(N*rates[0]-1)/(N-1)))<1.e-10
            out[h,l] = [*rates,*rows,*rescue]
    return out


def write(path,names,rows):
    with path.open('w',newline='',encoding='utf8') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow(names)
        for row in rows:
            w.writerow(['' if isinstance(v,float) and np.isnan(v) else
                        f'{v:.9f}' if isinstance(v,float) else v for v in row])


def tests(x):
    def g(y,s=2,age=2):
        return x[:,s,age,COL.index(y)]
    d = lambda i,k:g('different',i,k)
    t0 = g('sampled_disagreement',0,3)-.5*(g('sampled_disagreement',0,0)+g('sampled_disagreement',0,7))
    return [('shared L',d(2,2),.125,.012),('private M',d(0,3),.2524,.012),
            ('fall',d(2,2)-d(2,3),.015,None),('rise',d(0,3)-d(0,2),.020,None),
            ('half M',d(1,3),.22147,.012),
            ('same private',d(0,3)-g('same',0,3),0.,.003),
            ('same half',d(1,3)-g('same',1,3),.005,None),
            ('one',g('h1',2,4),.88813,.020),('two',g('h2',2,4),.97689,.020),
            ('late two',g('h2',2,7),.61948,.020),
            ('offers',t0,.20,None),('renew',g('both_retain'),.10,None)]


def main(folder,jobs):
    folder.mkdir(exist_ok=True,parents=True)
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        x = np.stack(list(pool.map(run,range(J),chunksize=8)))
    write(folder/'mean.csv',['share','age']+COL,
          [[s,c,*x[:,i,l].mean(axis=0)] for i,s in enumerate(SHARES) for l,c in enumerate(AGES)])
    tt = tests(x)
    k = t.isf(.025/len(tt), J-1)
    rows = []
    for name,a,center,tol in tt:
        mu = a.mean()
        r = k*a.std(ddof=1)/np.sqrt(J)
        ok = mu-r>center if tol is None else abs(mu-center)+r<tol
        rows.append([name,mu,mu-r,mu+r,center,tol,int(ok)])
        print(name, *(round(v,6) for v in [mu,mu-r,mu+r]), int(ok))
    write(folder/'tests.csv',['test','mean','lower','upper','margin','tolerance','pass'],rows)
    write(folder/'histories.csv',['history']+[name for name,*_ in tt],
          [[i,*[a[i] for _,a,_,_ in tt]] for i in range(J)])


if __name__=='__main__':
    main(Path(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 1)
