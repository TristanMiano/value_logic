"""Transfer a priced choice to keep numeric judgments or only their signed verdicts."""
from dataclasses import dataclass
from statistics import mean
import numpy as np
from real_third import graph_and_pairs
from peer_circles import bit_indices
from social_data import CONDITIONS, panel
from third_receipt import benefit

DISTANCES = (-1.0,0.0,0.025,0.05,0.10,0.20,0.50)


@dataclass(frozen=True)
class Case:
    weight: float
    high: bool
    distance: float
    numeric_two: float
    numeric_three: float
    sign_three: float


def observations(peers,row):
    graph,pairs = graph_and_pairs(peers)
    seen = sum(1<<i for i,v in enumerate(row.private) if v is not None)
    pairs = [s for s in pairs if s&seen==s]
    if not pairs:
        return None
    target = row.truth>=0.5
    values = []
    for pair in pairs:
        i,j = bit_indices(pair)
        a,b = row.private[i],row.private[j]
        if (a>=0.5)==(b>=0.5):
            continue
        pos = 1<<(i if a>=0.5 else j)
        neg = pair^pos
        plus,minus = graph.forced(pos,neg)
        candidates = list(bit_indices(seen & ~(plus|minus)))
        if not candidates:
            continue
        gains = [benefit(graph,pos,neg,k) for k in candidates]
        best = [row.private[k] for k,v in zip(candidates,gains) if v==max(gains)]
        first = (a+b)/2
        # Each random tied seat is evaluated separately; the buyer receives only one.
        correct_two = (first>=0.5)==target
        correct_three = mean(((a+b+c)/3>=0.5)==target for c in best)
        third_sign = mean((c>=0.5)==target for c in best)
        values.append(Case(1/len(pairs),target,abs(first-0.5),correct_two,correct_three,third_sign))
    return values


def collect():
    games = panel()
    truths = sorted({r.truth for rounds in games.values() for r in rounds[1:]})
    folds = {value:i%2 for i,value in enumerate(truths)}
    by_game = {}
    for game,rounds in games.items():
        items = []
        for t in range(1,20):
            cases = observations(rounds[t-1].peers,rounds[t])
            if cases is not None:
                items.append((folds[rounds[t].truth],cases))
        by_game[game] = items
    print("distinct target values",len(truths),"items per alternating fold",sum(f==0 for f in folds.values()),sum(folds.values()))
    return by_game


def policy(case, method, setting):
    if method=="numeric":
        buy = case.distance<=setting
        correct = case.numeric_three if buy else case.numeric_two
    elif setting=="buy":
        buy,correct = True,case.sign_three
    else:
        buy,correct = False,case.high==(setting=="high")
    return np.array([1.0,correct,float(buy),12*(2*correct-1)-buy])


def evaluate(games,method,settings):
    totals = {}
    for key,items in games.items():
        rounds = [cases for fold,cases in items if fold in settings]
        if not rounds:
            continue
        total = np.zeros(4)
        for fold,cases in items:
            if fold in settings:
                for c in cases:
                    total += c.weight*policy(c,method,settings[fold])
        totals[key] = total/len(rounds)
    return totals


def combine(totals):
    combined = np.mean(list(totals.values()),axis=0)
    return combined[1:]/combined[0]


def main():
    all_games = collect()
    train = {g:v for g,v in all_games.items() if g[0]=="dynamic"}
    test = {g:v for g,v in all_games.items() if g[0]!="dynamic"}
    output = {}
    for method,settings in (("numeric",DISTANCES),("sign",("low","high","buy"))):
        trained = {}
        for target in (0,1):
            scored = [(s,combine(evaluate(train,method,{1-target:s}))[2]) for s in settings]
            trained[target] = max(scored,key=lambda p:p[1])[0]
            print("fit for held out fold",target,method,[(s,round(v,3)) for s,v in scored])
        output[method+" trained"] = evaluate(test,method,trained)
        for s in settings:
            output[method+" "+str(s)] = evaluate(test,method,{0:s,1:s})
    for name,result in output.items():
        print("E2",name,len(result),"accuracy, purchase rate, net",np.round(combine(result),6))
    rng = np.random.default_rng(4695)
    rep = {k:np.zeros((6000,4)) for k in ("numeric trained","sign trained","numeric -1.0","numeric 0.5")}
    for condition in CONDITIONS[1:]:
        keys = sorted(k for k in test if k[0]==condition)
        indices = rng.integers(len(keys),size=(6000,len(keys)))
        for key,samples in rep.items():
            rows = np.array([output[key][g] for g in keys])
            samples += rows[indices].sum(axis=1)/len(test)
    for a,b in [("numeric trained","sign trained"),("numeric trained","numeric -1.0"),("numeric trained","numeric 0.5")]:
        ra,rb = rep[a],rep[b]
        gaps = ra[:,3]/ra[:,0]-rb[:,3]/rb[:,0]
        print("paired net",a,b,np.round(np.quantile(gaps,[0.025,0.975]),5))


if __name__=="__main__":
    main()
