"""Evaluate compressed teaching scores, factorize training and deployment variation."""
from pathlib import Path
import sys
import numpy as np
from compound import *
from broker import compare

DIRECTIONS = ('menu','order')
REPEAT = ('source','target','both')
NOTES = ('primary','twin')
SIZES = (2,3,6)


def population(signals,g,bids):
    a,b = signals.transpose(2,0,1)
    x = dictionary(signals)
    methods = bids
    learned = x@methods.T
    six = methods[METHODS.index('six')]
    two = methods[METHODS.index('two')]
    cross = six[3]*x[:,:,3]
    y = np.stack([learned[:,:,2]-cross,b*six[1]+cross,learned[:,:,2]-2*cross,
                 learned[:,:,0]-two[3]*x[:,:,3]])
    rolls = np.concatenate([learned.transpose(2,0,1),y])
    ratings = rolls.argsort(kind='stable').argsort(kind='stable').astype(np.int8)
    index = [0,1,4,6,7]
    return tuple(np.concatenate((ratings[:-4],v[index],ratings[-4:])) for v in g)


def reuse(data,source,m):
    forecasts,z = data
    x = forecasts.reshape(2,-1,6,2)
    y = z.reshape(-1,6,2).transpose(2,0,1)
    # 2 independent Othello sources, two independent teachers to describe
    # a common deployment. Grade all four combinations, grouped by task.
    amounts,decisions = [],[]
    for pred in x:
        g = arrange(*pred.transpose(2,0,1),m)
        policy = [population(pred,g,w) for w in source]
        decisions.append(policy)
        group = []
        for hi,lo in policy:
            u,v = rank_weights(6,m)
            a,b = y
            aa,bb = ((u+v)[hi]*a).sum(-1),((u+v)[hi]*b).sum(-1)
            cc,dd = ((u-v)[lo]*a).sum(-1),((u-v)[lo]*b).sum(-1)
            gains = np.stack([.5*(aa+bb+cc-dd),.5*(aa+cc),.5*(bb-dd),
                              aa+bb,cc-dd,aa,cc],-1)
            reduced = gains.reshape(len(VARIANTS),len(INDEPENDENT),-1,7).mean(2)
            np.testing.assert_allclose(reduced.mean(1),marks(hi,lo,y,m),atol=1.e-7)
            group.append(reduced)
        amounts.append(group)
    (a,b),(c,d) = decisions
    overlap = np.stack([.5*(compare([f,g],m)+compare([i,j],m))
                        for (f,g,i,j) in [(a,b,c,d),(a,c,b,d),(a,d,b,c)]])
    return np.array(amounts),overlap


def grade(work,source,target=14,k=160,count=960):
    data = inputs(work,target,k,INDEPENDENT,count)
    scores,agreement = zip(*(reuse(data,source,m) for m in SIZES))
    return np.stack(scores),np.stack(agreement)


def load(work,k,which=0):
    return np.stack([np.load(work/'paired'/str(n)/str(k)/'compound.npz')['records'][which]
                     for n in (8,12)])


def run(work,k):
    source = load(work,k-88)
    x,y = grade(work,source,14,k)
    np.savez(work/'paired'/'14'/str(k)/'further.npz',gain=x,same=y)


if __name__=='__main__':
    for job in sys.argv[2:]:
        run(Path(sys.argv[1]),int(job))
