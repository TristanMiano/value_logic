"""Replay inherited ratings against later private judgments, before seeing the settled answer."""
from collections import Counter, defaultdict
from math import exp
from statistics import mean
import numpy as np
from social_data import CONDITIONS, panel

METHODS = ("equal","one hop","recursive","private history","revised history","revised actual","select four")
BLOCKS = ((1,20),(1,5),(6,10),(11,15),(16,20),(10,10),(11,11),(12,12))


def network_weights(peers, gamma=0.5):
    n = len(peers)
    seed = np.full(n,1/n)
    trans = np.empty((n,n))
    for i, followers in enumerate(peers):
        trans[i] = 0
        if followers:
            trans[i,list(followers)] = 1/len(followers)
        else:
            trans[i] = seed
    one = (1-gamma)*seed+gamma*trans.T@seed
    recursive = np.linalg.solve(np.eye(n)-gamma*trans.T,(1-gamma)*seed)
    assert abs(recursive.sum()-1)<1e-10 and min(recursive)>0
    return one,recursive


def weighted(guesses, weights):
    entries = [(v,w) for v,w in zip(guesses,weights) if v is not None and w>0]
    if entries:
        return sum(v*w for v,w in entries)/sum(w for _,w in entries)
    return None


class Track:
    def __init__(self,n):
        self.total = np.full(n,0.25)
        self.count = np.ones(n)
    def rates(self):
        return self.total/self.count
    def learn(self, guesses, truth):
        self.total *= 0.8
        self.count *= 0.8
        for i,v in enumerate(guesses):
            if v is not None:
                self.total[i] += abs(v-truth)
                self.count[i] += 1


def select_four(guesses, rates):
    """Equal treatment of ties at fourth among the current available private judgments."""
    pool = [rate for v,rate in zip(guesses,rates) if v is not None]
    if len(pool)<=4:
        return weighted(guesses,[1]*len(guesses))
    cutoff = sorted(pool)[3]
    tie_weight = (4-sum(v<cutoff for v in pool))/pool.count(cutoff)
    return weighted(guesses,[1 if v<cutoff else tie_weight if v==cutoff else 0 for v in rates])


def replay(rounds):
    n = len(rounds[0].private)
    private,revised = Track(n),Track(n)
    graph = [()]*n
    output = []
    for row in rounds:
        one,recursive = network_weights(graph)
        scores = (weighted(row.private,[1]*n), weighted(row.private,one),weighted(row.private,recursive),
                  weighted(row.private,np.exp(-4*private.rates())),weighted(row.private,np.exp(-4*revised.rates())),
                  weighted(row.revised,[1]*n), select_four(row.private,private.rates()))
        output.append([abs(v-row.truth) if v is not None else np.nan for v in scores])
        private.learn(row.private,row.truth)
        revised.learn(row.revised,row.truth)
        graph = row.peers
    return np.asarray(output)


def grouped_values(games, span):
    start,end = span
    by_group = {}
    for group, array in games.items():
        block = array[start-1:end]
        common = np.isfinite(block).all(axis=1)
        if np.any(common):
            by_group[group] = np.mean(block[common],axis=0)
    return by_group


def bootstrap(groups, rng):
    """Equal games, resampled within the four original dynamic conditions."""
    replicates = np.zeros((10000,len(METHODS)))
    for cond in CONDITIONS:
        matrix = np.asarray([v for (c,_),v in groups.items() if c==cond])
        if len(matrix):
            indices = rng.integers(len(matrix),size=(len(replicates),len(matrix)))
            replicates += matrix[indices].sum(axis=1)/len(groups)
    return replicates


def main():
    panel_data = panel()
    games = {group:replay(rounds) for group,rounds in panel_data.items()}
    print("methods",METHODS)
    print("groups",Counter(k[0] for k in games),"all-method rounds",
          sum(np.isfinite(results).all(axis=1).sum() for results in games.values()))
    rng = np.random.default_rng(4607)
    for block in BLOCKS:
        groups = grouped_values(games,block)
        rows = np.asarray(list(groups.values()))
        means = rows.mean(axis=0)
        replicates = bootstrap(groups,rng)
        print("rounds",block,"games",len(rows),"MAEs",np.round(means,6))
        for a,b in [(1,0),(2,1),(3,0),(3,4),(5,0),(6,3)]:
            diffs = rows[:,a]-rows[:,b]
            lo,hi = np.quantile(replicates[:,a]-replicates[:,b], [0.025,0.975])
            print(METHODS[a],"/",METHODS[b],f"delta {diffs.mean():.6f} [{lo:.6f},{hi:.6f}]",
                  "lower/tie/higher",sum(diffs < -1e-12),sum(abs(diffs)<=1e-12),sum(diffs>1e-12))
    for condition in CONDITIONS:
        rows = [v for (c,_),v in grouped_values(games,(1,20)).items() if c==condition]
        print("condition",condition,len(rows),np.round(np.mean(rows,axis=0),6))


if __name__ == "__main__":
    main()
