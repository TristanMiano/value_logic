"""Post-score propagation diagnostic. Uses original archive locally, no respondent records saved."""
import argparse
from pathlib import Path
import numpy as np
from scipy.sparse.csgraph import connected_components
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path

from preferences import original


def prepare(archive):
    items, x, _, labs = original(archive)
    score = np.full((len(items),100), -1)
    np.put_along_axis(score,items,x,axis=1)
    m = (score>=0).astype(int)
    counts = m.T @ m
    n = counts.shape[0]
    # 5 by 5 score-cell counts for every service pair.
    f = np.eye(6,dtype=int)[score][:,:,:5].reshape(len(x),-1)
    joint = (f.T@f).reshape(n,5,n,5).transpose(0,2,1,3)
    assert np.array_equal(joint.sum(axis=(2,3)),counts)
    gaps = np.abs(np.arange(5)[:,None]-np.arange(5)[None,:])
    identical = 1-(joint*gaps).sum(axis=(2,3))/np.maximum(counts,1)/4
    independent = ((joint*(np.outer(np.arange(5),np.arange(5))+
                             np.outer(4-np.arange(5),4-np.arange(5)))).sum(axis=(2,3))
                   /np.maximum(counts,1)/16)
    return score,items,labs[:,0],counts,joint,identical,independent


def triples(eligible, grp):
    # Independent score check from admissible comparisons by query.
    tri,weights = [],[]
    for i,options in enumerate(eligible):
        y = np.flatnonzero(options & (grp==grp[i]))
        n = np.flatnonzero(options & (grp!=grp[i]))
        if len(y)*len(n)>0:
            for j in y:
                for k in n:
                    tri.append((i,j,k))
                    weights.append(1/(len(y)*len(n)))
    weights = np.array(weights)
    return np.array(tri).T, weights/weights.sum()


def lower(rows,L,U):
    (i,j,k),weight = rows
    # Roundoff tolerance for exact integer-ratio ties on the fixed replays.
    diff = np.round(L[i,j]-U[i,k],12)
    return weight @ ((np.sign(diff)+1)/2)


def paid(hubs,V,counts,joint):
    hub = np.zeros(100,dtype=bool)
    hub[hubs]=True
    edges = (hub[:,None]|hub[None,:]) & ~np.eye(100,dtype=bool) & (counts>0)
    lock = np.ones(V.shape,dtype=bool)
    for k in [1,2,3]:
        graph = edges & (joint[:,:,k,k]>0)
        _,z=connected_components(graph,directed=False)
        com = z==z[hubs[0]]
        lock &= (V!=k)|com
    return hub,edges,lock


def weakest(V,counts,joint,edges,gap, *, cuts=False):
    # Cut events S_ia = {fee_i <= a}, with p_ia = a/4. Directed edge A -> B
    # of length l bounds P(A and not B). All cuts at the same item are nested.
    prob = np.tile(np.arange(5)/4,100)
    dist = np.minimum(prob[:,None],1-prob[None,:])
    def add(i,a,j,b,cost):
        z,w=5*i+a,5*j+b
        dist[z,w] = min(dist[z,w],cost)
        dist[w,z] = min(dist[w,z],cost+prob[w]-prob[z])
    for i in range(100):
        for a in range(4):
            add(i,a,i,a+1,0)
    for i,j in zip(*np.nonzero(np.triu(edges,1))):
        for a,b in zip(*np.nonzero(joint[i,j])):
            loss = gap*counts[i,j]/(2*joint[i,j,a,b])
            if a<=b:
                add(i,a,j,b,loss)
            else:
                add(j,b,i,a,loss)
    # Preserve genuine zero length edges in the sparse graph.
    sparse = csr_matrix((dist.ravel(),np.tile(np.arange(500),500),np.arange(501)*500),
                        shape=(500,500))
    dist = shortest_path(sparse,directed=True,method="FW")
    assert (np.diag(dist)==0).all()
    if cuts:
        return dist
    out = np.zeros_like(counts,dtype=float)
    for a in range(5):
        for b in range(5):
            costs = dist[a::5,b::5] if a<=b else dist[b::5,a::5].T
            out += 2*joint[:,:,a,b]*costs
    return out/np.maximum(counts,1)


def replay(V,items,counts,designs):
    rng = np.random.default_rng(5300127)
    groups = []
    for c in (slice(None),slice(None,2500),slice(2500,None)):
        groups.append(np.bincount(items[c].ravel(),minlength=100))
    # Work directly with sparse purchases, independently of the first
    # implementation of per-user item pairing.
    rates = []
    known = [csr_matrix(v & (V>=0),dtype=np.float64) for _,v in designs]
    for _ in range(128):
        B = V>=rng.integers(1,5,size=(len(items),1))
        rng.integers(1,5,size=items.shape)
        for g in groups:
            for length in g:
                rng.permutation(length)  # match permutation controls
        this = []
        for (rows,lock),z in zip(designs,known):
            b = z.multiply(B).tocsr()
            f = z-b
            loss = (b.T@f).toarray()
            score = (b.T@b+f.T@f).toarray()
            divisor = np.maximum(1,counts)
            low = score/divisor
            high = 1-(loss+loss.T)/divisor
            this.append(lower(rows,low,high))
        rates.append(this)
    print("one record envelope mean",np.mean(rates,axis=0))
    print("one record envelope SE",np.std(rates,axis=0,ddof=1)/np.sqrt(len(rates)))
    assert abs(np.mean(rates,axis=0)[0]-.768829)<1e-6


def main(archive):
    V,items,labels,counts,joint,exact,sep = prepare(archive)
    allq = (counts>=20) & ~np.eye(100,dtype=bool)
    rank = np.argsort(-np.diag(counts),kind="stable")
    alltrip = triples(allq,labels)
    assert abs(lower(alltrip,exact,exact)-.829897)<1e-6
    plans = [(alltrip,np.ones_like(V,dtype=bool))]
    for h in (1,3,10,100):
        hub,edges,lock = paid(rank[:h],V,counts,joint)
        q = allq if h==100 else allq & ~edges
        pairset = alltrip if h==100 else triples(q,labels)
        plans.extend([(pairset,np.ones_like(lock)),(pairset,lock)])
        elig = np.unique(pairset[0][0]).size
        print("hubs",h,"covered links",edges.sum()//2,"unlocked",(~lock).sum(),
              "queries",elig,"comparisons",len(pairset[1]),
              "gain",np.mean((exact-sep)[edges]))
        print("mean record baseline",lower(pairset,exact,exact))
        for delta in [0,.0001,.001,.01]:
            width = weakest(V,counts,joint,edges,delta)
            print(delta,"mean width",width[q].mean(),"guaranteed",
                  lower(pairset,exact-width,exact))
    replay(V,items,counts,plans)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument("archive",type=Path)
    main(p.parse_args().archive)
