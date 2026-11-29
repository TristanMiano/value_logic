"""Evaluate the paid third peer against actual presocial judgments and settled correlation tasks."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import chain
import numpy as np
from peer_circles import Circle, bit_indices
from third_receipt import benefit
from social_data import CONDITIONS, panel

METHODS = ("best graph gain","most followed","random")
BASE = 6
MEASURES = ("third accurate","gross gain","net with option","buys","predicted gross")
WIDTH = BASE+len(METHODS)*len(MEASURES)


def score(counts,state):
    plus,minus = counts
    margin = plus.bit_count()-minus.bit_count()
    return margin if state else -margin


@lru_cache(maxsize=32)
def graph_and_pairs(peers):
    graph = Circle(peers)
    pairs = graph.minimum_sets()
    return graph, pairs if pairs[0].bit_count()==2 else []


def round_result(peers,row,inclusive=True):
    def positive(v):
        return v>=0.5 if inclusive else v>0.5
    graph,pairs = graph_and_pairs(peers)
    seen = sum(1<<i for i,v in enumerate(row.private) if v is not None)
    pairs = [s for s in pairs if s & seen == s]
    if not pairs:
        return None
    state = positive(row.truth)
    signs = sum(1<<i for i,v in enumerate(row.private) if v is not None and positive(v))
    totals = np.zeros(WIDTH)
    for pair in pairs:
        plus,minus = pair & signs,pair & ~signs
        if not plus or not minus:
            totals[0] += 1
            totals[1] += bool(plus)==state
            continue
        totals[2] += 1
        old = graph.forced(plus,minus)
        available = seen & ~(old[0] | old[1])
        if not available:
            continue
        totals[3] += 1
        totals[4] += state
        totals[5] += score(old,state)
        choices = list(bit_indices(available))
        model = [float(benefit(graph,plus,minus,i)) for i in choices]
        pop = [graph.popularity[i] for i in choices]
        outcomes = []
        for i,expected in zip(choices,model):
            bit = 1<<i
            vote = bool(signs & bit)
            new = graph.forced(plus|(bit if vote else 0),minus|(0 if vote else bit))
            gross = score(new,state)-score(old,state)
            buy = expected>1
            outcomes.append((vote==state,gross,(gross-1)*buy,buy,expected))
        masks = ([k for k,s in enumerate(model) if s==max(model)],
                 [k for k,s in enumerate(pop) if s==max(pop)], list(range(len(choices))))
        entry = [np.asarray([outcomes[k] for k in mask]).mean(axis=0) for mask in masks]
        totals[BASE:] += list(chain.from_iterable(entry))
    return totals/len(pairs)


def estimates(raw):
    value = np.mean(raw,axis=0)
    n = value[3]
    base = (value[0],value[1]/value[0],value[2],n,value[4]/n,value[5]/n)
    return np.array([*base,*(value[BASE:]/n)])


def main():
    original = panel()
    for inclusive in (True,False):
        by_game = {}
        counts = Counter()
        for game,rounds in original.items():
            rows = []
            for t in range(1,20):
                counts["possible"] += 1
                obs = round_result(rounds[t-1].peers,rounds[t],inclusive)
                if obs is not None:
                    rows.append(obs)
                    counts["eligible"] += 1
                    counts["true correlation exactly at cutoff"] += rounds[t].truth==0.5
            if rows:
                by_game[game] = np.mean(rows,axis=0)
        point = estimates(list(by_game.values()))
        print("inclusive",inclusive,"group count",len(by_game),"rounds",dict(counts),
              "agreements, correct given agreement, splits, served, high given served, base payoff",
              np.round(point[:BASE],6))
        for j,name in enumerate(METHODS):
            off = BASE+len(MEASURES)*j
            print(name,np.round(point[off:off+len(MEASURES)],5))
        if inclusive:
            rng = np.random.default_rng(4682)
            replicas = np.zeros((5000,WIDTH))
            for cond in CONDITIONS:
                rows = np.asarray([v for (c,_),v in by_game.items() if c==cond])
                idx = rng.integers(len(rows),size=(len(replicas),len(rows)))
                replicas += rows[idx].sum(axis=1)/len(by_game)
            stats = np.array([estimates([r]) for r in replicas])
            intervals = np.quantile(stats,[.025,.975],axis=0)
            print("net options class-stratified group bootstrap",
                  np.round(intervals[:,[BASE+2,BASE+7,BASE+12]],5))
            paired = stats[:,BASE+2]-stats[:,BASE+12]
            print("best minus random net interval",np.round(np.quantile(paired,[.025,.975]),5))


if __name__ == "__main__":
    main()
