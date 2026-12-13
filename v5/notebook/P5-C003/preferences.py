"""Prospective human preference analysis. Reads local original archive, publishes no data."""
import argparse
import hashlib
from pathlib import Path
import zipfile
import numpy as np


DIGEST = "4f8bbf3acd6f796cb3d0add6c73c394664982c57d3b48e75e92014e5278558a8"


def original(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest() == DIGEST
    with zipfile.ZipFile(path) as z:
        def lines(name):
            return z.read("sushi3-2016/"+name).splitlines()

        full = np.loadtxt(lines("sushi3b.5000.10.score"), dtype=int)
        order = np.loadtxt(lines("sushi3b.5000.10.order")[1:], dtype=int)[:, 2:]
        # Only load metadata needed to score. Ignore names, personal features, demographics.
        labels = np.loadtxt(lines("sushi3.idata"), usecols=[0, 4, 3, 2], dtype=int)
    assert full.shape == (5000, 100) and (labels[:,0] == np.arange(100)).all()
    assert ((full>=0).sum(axis=1)==10).all()
    items = np.nonzero(full>=0)[1].reshape(-1,10)
    assert np.array_equal(np.sort(order,axis=1),items)
    top = (items[:,:,None] == order[:,None,:5]).any(axis=2)
    return items, np.take_along_axis(full,items,axis=1), top, labels[:,1:]


class Evaluation:
    """All admissible item pairs and grouped yes/no comparisons."""
    def __init__(self, count, group, minimum):
        self.truth = group[:,None] == group[None,:]
        p = count >= minimum
        np.fill_diagonal(p,False)
        self.eligible = ((p&self.truth).any(axis=1) & (p&~self.truth).any(axis=1))
        self.pairs = p
        triads, weights = [], []
        for i in np.flatnonzero(self.eligible):
            yes = np.flatnonzero(p[i]&self.truth[i])
            no = np.flatnonzero(p[i]&~self.truth[i])
            triads.extend([(i,j,k) for j in yes for k in no])
            weights.extend([1/(len(yes)*len(no))]*(len(yes)*len(no)))
        self.t = np.asarray(triads).T
        self.weights = np.array(weights)/self.eligible.sum()
        print("queries, eligible unordered pairs, triads", self.eligible.sum(),
              int(p.sum()//2), len(self.weights))

    def score(self, table):
        i,j,k = self.t
        s = np.round(table,12)
        auc = self.weights @ ((1+np.sign(s[i,j]-s[i,k]))/2)
        tops = np.where(self.pairs, s, -np.inf).max(axis=1)
        chosen = self.pairs & (s == tops[:,None])
        hits = (chosen&self.truth).sum(axis=1)/np.maximum(1,chosen.sum(axis=1))
        return np.array([auc, hits[self.eligible].mean()])


def pricing(item, x, fee, n=100):
    decision = (x>=fee).astype(float)
    key = (4*item+fee-1).ravel()
    qty = np.bincount(key,minlength=n*4)
    paid = np.bincount(key,decision.ravel(),minlength=n*4)
    center = (paid/np.maximum(qty,1))[key].reshape(x.shape)
    return decision, decision-center


class Trial:
    def __init__(self, item, x, top, labels, minimum):
        self.n = 100
        self.item, self.x = item,x
        self.i,self.j = np.triu_indices(10,1)
        self.pairs = (item[:,self.i]*self.n+item[:,self.j]).ravel()
        self.count = self.both(np.ones(len(self.pairs)))
        self.freq = np.bincount(item.ravel(),minlength=self.n)
        self.denom = np.maximum(1,self.count)
        assert self.count.sum() == 90*len(item)
        tables = dict(chance=self.count*0, coverage=self.count.astype(float),
                      ranks=self.same(top))
        for t in range(1,5):
            y,cen = pricing(item,x,t)
            tables["fixed"+str(t)] = self.same(y)
            if t==3:
                tables["fixed3_centered"] = self.product(cen)
        u = self.mean(x)
        tables["full_mean"] = -np.abs(u[:,None]-u[None,:])
        tables["full_abs"] = -self.both(np.abs(x[:,self.i]-x[:,self.j]))/self.denom
        tables["full_centered"] = self.product(x-u[item])
        self.eval = [Evaluation(self.count, group, minimum) for group in labels.T]
        self.fixed = {k:self.score(t) for k,t in tables.items()}
        self.random = []

    def both(self, values):
        mat = np.bincount(self.pairs,values.ravel(),minlength=self.n**2).reshape((self.n,)*2)
        return mat+mat.T

    def mean(self, values):
        return np.bincount(self.item.ravel(),values.ravel(),minlength=self.n)/np.maximum(1,self.freq)

    def product(self, y):
        return self.both(y[:,self.i]*y[:,self.j])/self.denom

    def same(self, y):
        return self.both(y[:,self.i]==y[:,self.j])/self.denom

    def score(self, table):
        return np.array([ev.score(table) for ev in self.eval])

    def replay(self, shared, separate, shuffled):
        b,c = pricing(self.item,self.x,shared)
        d,e = pricing(self.item,self.x,separate)
        u = self.mean(b)
        tables = dict(common=self.same(b),separate=self.same(d),
                      common_mean=-np.abs(u[:,None]-u[None,:]),
                      common_log=self.product(c),separate_log=self.product(e),
                      shuffled=self.same(shuffled>=shared))
        self.random.append({k:self.score(t) for k,t in tables.items()})

    def report(self):
        stats = {k:np.array([r[k] for r in self.random]) for k in self.random[0]}
        for k,v in self.fixed.items():
            stats[k] = np.broadcast_to(v,stats["common"].shape)
        for k,v in stats.items():
            print(k, " ".join(f"{x:.6f}" for x in v.mean(axis=0).ravel()))
        for k,v in stats.items():
            if k == "common":
                continue
            diff = (stats["common"]-v)[:,0,0]
            print("delta,SE",k, f"{diff.mean():.6f}", f"{diff.std(ddof=1)/np.sqrt(len(diff)):.6f}")
        return stats


def run(path, replays=128):
    items,x,top,labels = original(path)
    cuts = [slice(None), slice(None,2500), slice(2500,None)]
    trials = [Trial(items[c],x[c],top[c],labels if i==0 else labels[:,:1],20 if i==0 else 10)
              for i,c in enumerate(cuts)]
    # Same random fees throughout. Shuffle labels of respondents within each item
    # and within each part for the two split diagnostics.
    positions = []
    for c in cuts:
        order = np.argsort(items[c].ravel())
        positions.append(np.split(order,np.cumsum(np.bincount(items[c].ravel(),minlength=100))[:-1]))
    rng = np.random.default_rng(5300127)
    for _ in range(replays):
        shared = rng.integers(1,5,size=(len(items),1))
        separate = rng.integers(1,5,size=items.shape)
        for c,t,groups in zip(cuts,trials,positions):
            shuffled = x[c].copy().ravel()
            for pos in groups:
                shuffled[pos]=rng.permutation(shuffled[pos])
            t.replay(shared[c],separate[c],shuffled.reshape(-1,10))
    return [t.report() for t in trials]


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("zip",type=Path)
    run(parser.parse_args().zip)
