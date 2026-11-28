"""What a passive handoff or a chosen pair of exemplars preserves on 48 physical stimuli."""

import argparse
from pathlib import Path

import numpy as np

from human_labels import CHAINS, FEATURES, facts, load


def projection(words):
    equivalent=words[:,None]==words[None,:]
    return equivalent/equivalent.sum(axis=1,keepdims=True)


def anchor_value(kernel,signals):
    values,vectors=np.linalg.eigh(kernel)
    coords=vectors.T@signals
    transient=values<1-1e-10
    value=np.sum(coords[transient]**2/(1-values[transient,None]**2),axis=0)/(2*len(signals))
    return float(values[-2]),value


def retained(pieces,signals,horizons):
    kernel=np.mean(pieces,axis=0)
    old=np.eye(len(kernel))
    known=np.eye(len(kernel))
    norm=(signals**2).sum(axis=0)
    output={}
    for h in range(1,max(horizons)+1):
        old=kernel@old
        known=np.mean([p@known@p for p in pieces],axis=0)
        if h in horizons:
            hidden_ratio=np.sum((old@signals)**2,axis=0)/norm
            known_ratio=np.sum(signals*(known@signals),axis=0)/norm
            assert np.all(known_ratio>=hidden_ratio-1e-10)
            output[h]=np.array([hidden_ratio,known_ratio])
    return output


def margins(triangle):
    # The signs equal human_labels.facts; magnitudes break prototype ties.
    (x,y),(b,c),(d,e)=triangle
    lengths=((b-d)**2+(c-e)**2,(d-x)**2+(e-y)**2,(x-b)**2+(y-c)**2)
    cross=(b-x)*(e-y)-(c-y)*(d-x)
    return [sum(lengths)-2*max(lengths), min(lengths[1:])-lengths[0],
            b+d-2*x,c+e-2*y,abs(cross)-2*480**2/16,cross]


def exemplars(words,scores):
    yes,no=np.where(scores>0)[0],np.where(scores<=0)[0]
    pairs=[(int(i),int(j)) for i in yes for j in no]
    def cost(pair,screen):
        i,j=pair
        return np.count_nonzero(screen[:,i]==screen[:,j]), -(scores[i]-scores[j]),i,j
    full=sum(cost(pair,words)[0]==0 for pair in pairs)
    anonymous=sum(set(words[:,i]).isdisjoint(words[:,j]) for i,j in pairs)
    trained=min(pairs,key=lambda pair:cost(pair,words[:6]))
    blind=min(pairs,key=lambda pair:cost(pair,words[:0]))
    def rate(pair):
        return 1-cost(pair,words[6:])[0]/4
    return full,anonymous,rate(trained),rate(blind),np.mean([rate(p) for p in pairs])


def analyze(data,permutations):
    triangles=[r.triangle for r in data[1,"A",1,"s"]]
    values=np.asarray([facts(x) for x in triangles],dtype=float)
    metric=np.asarray([margins(x) for x in triangles])
    assert np.array_equal(metric>0,values)
    signals=values-values.mean(axis=0)
    rng=np.random.default_rng(402711)
    for experiment,chains in CHAINS.items():
        futures=[]
        anchors=[]
        schedules=[]
        for chain in chains:
            names=np.array([[r.word for r in data[experiment,chain,g,"s"]] for g in range(1,11)])
            pieces=np.array([projection(n) for n in names])
            kernel=pieces.mean(axis=0)
            second,anchor=anchor_value(kernel,signals)
            assert np.sum(np.linalg.eigvalsh(kernel)>1-1e-10)==1
            null=[]
            for _ in range(permutations):
                scrambled=[]
                for p in pieces:
                    order=rng.permutation(len(signals))
                    scrambled.append(p[np.ix_(order,order)])
                null.append(np.linalg.eigvalsh(np.mean(scrambled,axis=0))[-2])
            schedules.append(retained(pieces,signals,(1,3,10)))
            anchors.append(anchor)
            reports=[exemplars(names,metric[:,j]) for j in range(values.shape[1])]
            futures.append(reports)
            print("Chain",chain,"best centered retention eigenvalue / shuffled median / shuffled >= observed",
                  f"{second:.5f}",f"{np.median(null):.5f}",sum(v>=second for v in null),"/",len(null))
            print("  Area prototypes valid on all ten codes, school known / hidden; frozen pair separates last four",
                  reports[4][0],reports[4][1],reports[4][2])
        print("Experiment",experiment,"equal-chain averages")
        for h in (1,3,10):
            results=np.mean([x[h] for x in schedules],axis=0)
            print("  Handoffs",h,"area return fraction, hidden / known; mean over five visible, hidden / known",
                  *(f"{x:.5f}" for x in (*results[:,4],*results[:,:5].mean(axis=1))))
        price=np.mean(anchors,axis=0)
        print("  Break-even cost per physical reset, by feature",*[f"{v:.5f}" for v in price])
        for j in (4,5):
            rows=[f[j] for f in futures]
            print(" ",FEATURES[j],"frozen-pair discrimination on last four: trained / geometric extremes / random",
                  *(f"{np.mean([r[i] for r in rows]):.5f}" for i in (2,3,4)))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory",type=Path)
    parser.add_argument("--permutations",type=int,default=256)
    args=parser.parse_args()
    analyze(load(args.directory),args.permutations)


if __name__=="__main__":
    main()
