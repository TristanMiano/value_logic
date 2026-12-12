"""Fixed 64 paired teaching axes. Fresh 192 paired beneficiaries per block.

Everything is a payout on the final state. No coverage, transfer result or
trained model enters the construction of a reward.
"""
import numpy as np
from solve import Game, NAMES, standard


COMMON=("cell","local","public","mixture","bonus")
TEACH=COMMON+("shuffle","lottery")
EXAM=COMMON+("gate","cross","lottery")
BOARDS=("score margin","score total","adjacent own color","contacts","center",
        "threat margin","threat total","inversion","length")
FEATURES=dict(lines=BOARDS,count=BOARDS,gravity=BOARDS,connect=BOARDS,
    claims=("winner","claimed","lead","taken","largest","ones","twos","next","links"),
    bids=("margin","lots","money gap","money total","broke gap","broke count",
          "switches","length","first lot"),
    draw=("close","slack used","bold","safe","number","length","bust","bank","parity"),
    delivery=("cargo","distance","time","depot","edge","diagonal","three","two","empty"))
# Ordinary outcome plus seven interpretable variants, chosen before training.
ITEMS=dict(lines=(0,8,2,3,4,5,7),count=(1,2,3,4,5,6,7),gravity=(0,8,2,3,4,5,7),
           connect=(0,8,2,3,4,5,7),claims=(1,2,3,4,5,6,8),
           bids=(0,1,2,3,4,6,8),draw=(0,1,2,3,5,6,8),delivery=(0,1,2,3,4,5,6))


def interact(game,features):
    a,b=zip(*game.spec.relations)
    return features[:,a]*features[:,b]


def unit(z):
    sd=z.std(0)
    assert np.min(sd)>1e-10
    return (z-z.mean(0))/sd


def signed(series):
    return np.stack([series,-series],axis=-1).reshape(len(series),-1)


def basis(game):
    return [standard(f) for f in (game.cells,interact(game,game.cells),game.M)]


def paid(game,group,k,rng):
    x,r,m=basis(game)
    def score(z):
        return unit(z@rng.normal(size=(z.shape[1],k)))
    if group in COMMON[:3]:
        v=score([x,r,m][COMMON.index(group)])
    elif group=="mixture":
        v=unit(score(x)+score(r)+score(m))
    elif group=="bonus":
        v=unit(unit(game.W)[:,None]+score(x)+score(r))
    elif group=="lottery":
        v=unit(rng.normal(size=(game.e,k)))
    elif group=="shuffle":
        return np.stack([rng.permutation(game.W) for _ in range(k)],axis=1)
    elif group=="gate":
        # A quota: pay the top third of an independently weighted assessment.
        # Ties at the threshold all receive the award.
        z=unit(score(x)+score(r)+score(m))
        return 2.*(z>=np.quantile(z,2/3,axis=0))-1
    elif group=="cross":
        # A complementarity between two aggregates of terminal attributes.
        v=unit(score(x)*score(x))
    else:
        raise ValueError(group)
    return np.tanh(v)


def teachers(game):
    rng=np.random.default_rng([53121,NAMES.index(game.name)])
    a=ITEMS[game.name]
    named=np.column_stack((game.W,np.tanh(unit(game.M[:,a]))))
    labels=["outcome"]+[FEATURES[game.name][i] for i in a]
    pieces=[named]
    for group in TEACH:
        pieces.append(paid(game,group,8,rng))
        labels.extend(f"{group}.{i}" for i in range(8))
    return signed(np.column_stack(pieces)),[z+s for z in labels for s in ("+","-")]


def students(game,block,k=24):
    rng=np.random.default_rng([53122,NAMES.index(game.name),block])
    return signed(np.column_stack([paid(game,g,k,rng) for g in EXAM]))


def verify(game,blocks):
    teach,_=teachers(game)
    # Affine duplicates, including sign reversal, cannot inflate exam scores.
    u=unit(teach[:,::2])
    within=np.max(np.abs(u.T@u/game.e-np.eye(u.shape[1])))
    between=0.
    assert within<1.-1e-9
    for i in range(blocks):
        test=students(game,i)
        z=unit(test[:,::2])
        between=max(between,np.max(np.abs(u.T@z/game.e)))
        # Quota ties can duplicate *student* tasks. Test within each exam.
        assert np.max(np.abs(z.T@z/game.e-np.eye(z.shape[1])))<1.-1e-9
        assert np.max(np.abs(test))<=1.
    assert between<1.-1e-9
    return within,between


if __name__=="__main__":
    for name in NAMES:
        g=Game(name)
        print(name,verify(g,64))
