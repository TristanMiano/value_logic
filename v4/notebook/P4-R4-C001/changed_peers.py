"""Price a recorded change of reviewer in later task accuracy and later endorsements."""
from collections import Counter, defaultdict
import numpy as np
from peer_forecasts import Track
from social_data import CONDITIONS, panel

METHODS = ("actual", "uniform alternative", "old popularity", "old private record")
METRICS = ("old incoming","current private error","current revised error","next private error","next incoming")


def select(scores, k):
    """Inclusion probabilities among the top k with uniform ties at the cutoff."""
    scores = np.asarray(scores)
    cutoff = sorted(scores,reverse=True)[k-1]
    weights = np.asarray(scores>cutoff,dtype=float)
    tied = scores==cutoff
    weights[tied] = (k-weights.sum())/tied.sum()
    return weights/k


def degrees(peers):
    counts = Counter(j for row in peers for j in row)
    return np.array([counts[i] for i in range(len(peers))])


def process(rounds):
    track = Track(12)
    transitions = []
    for t,(old,new) in enumerate(zip(rounds,rounds[1:]),1):
        track.learn(old.private,old.truth)
        old_degrees,new_degrees = degrees(old.peers),degrees(new.peers)
        old_error = [abs(x-old.truth) if x is not None else np.nan for x in old.private]
        revised_error = [abs(x-old.truth) if x is not None else np.nan for x in old.revised]
        new_error = [abs(x-new.truth) if x is not None else np.nan for x in new.private]
        swaps,eligible,equal = 0,[],[]
        for i in range(12):
            before,after = set(old.peers[i]),set(new.peers[i])
            add,drop = sorted(after-before),sorted(before-after)
            if not add or not drop:
                continue
            swaps += 1
            pool = sorted(set(range(12))-before-{i})
            endpoint = np.column_stack([
                old_degrees-[int(j in before) for j in range(12)],old_error,revised_error,new_error,
                new_degrees-[int(j in after) for j in range(12)]])
            # Same scoring universe for every proposed replacement. No rankings read future outcomes.
            if not np.isfinite(endpoint[pool+drop]).all():
                continue
            weights = [[int(j in add)/len(add) for j in pool],np.ones(len(pool))/len(pool),
                       select(endpoint[pool,0],len(add)),select(-track.rates()[pool],len(add))]
            delta = np.asarray(weights)@endpoint[pool]-endpoint[drop].mean(axis=0)
            eligible.append(delta)
            if len(add)==len(drop):
                equal.append(delta)
        transitions.append((t,swaps,eligible,equal))
    return transitions


def summarize(games,within,matched=False):
    by_group = {}
    total = complete = transition_count = 0
    for key,rounds in games.items():
        selected = [row for row in rounds if row[0] in within]
        total += sum(row[1] for row in selected)
        events = [r[3 if matched else 2] for r in selected if r[3 if matched else 2]]
        complete += sum(len(v) for v in events)
        transition_count += len(events)
        if events:
            by_group[key] = np.mean([np.mean(e,axis=0) for e in events],axis=0)
    return by_group,(total,complete,transition_count)


def main():
    games = {k:process(rounds) for k,rounds in panel().items()}
    print("metrics",METRICS)
    for name,times,matched in [("all",range(1,20),False),("equal size",range(1,20),True),
                               ("before",range(1,10),False),("shock",(10,),False),("after",range(11,20),False)]:
        vals,counts = summarize(games,times,matched)
        print(name,"groups, possible swapping choosers, complete, group-rounds",len(vals),*counts)
        for method,delta in zip(METHODS,np.mean(list(vals.values()),axis=0)):
            print(method,np.round(delta,5))
    vals,_ = summarize(games,range(1,20))
    rng = np.random.default_rng(4643)
    all_boot = np.zeros((6000,len(METHODS),len(METRICS)))
    for cond in CONDITIONS:
        rows = np.array([v for (c,_),v in vals.items() if c==cond])
        print("actual by condition",cond,len(rows),np.round(rows[:,0,:].mean(axis=0),5))
        indices = rng.integers(len(rows),size=(6000,len(rows)))
        all_boot += rows[indices].sum(axis=1)/len(vals)
    for a,b in ((0,1),(0,2),(0,3),(2,3)):
        paired = all_boot[:,a,:]-all_boot[:,b,:]
        q = np.quantile(paired,[.025,.975],axis=0)
        print(METHODS[a],"minus",METHODS[b],"next error and next followers intervals",np.round(q[:,3:],5))


if __name__=="__main__":
    main()
