"""Can a reader use yesterday's transmitted words to make today's geometric decisions?"""

import argparse
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

import numpy as np

from human_labels import CHAINS, FEATURES, facts, load

BANDWIDTHS=("prior","exact",.1,.25,.5,1.)


@lru_cache(maxsize=200000)
def string_distance(a,b):
    """Levenshtein distance divided by the longer recorded string length."""
    if a==b:
        return 0.
    previous=list(range(len(b)+1))
    for i,first in enumerate(a,1):
        current=[i]
        for j,second in enumerate(b,1):
            current.append(min(current[-1]+1,previous[j]+1,previous[j-1]+(first!=second)))
        previous=current
    return previous[-1]/max(len(a),len(b))


def distances(queries,examples):
    return np.array([[string_distance(row.word,r.word) for r in examples] for row in queries])


def weighted(dist,labels,prediction,bandwidth,exclude_self=False,strength=1.):
    if bandwidth=="prior":
        return prediction
    kernel=(dist==0).astype(float) if bandwidth=="exact" else np.exp(-(dist/bandwidth)**2)
    if exclude_self:
        np.fill_diagonal(kernel,0.)
    return (kernel@labels+strength*prediction)/(kernel.sum(axis=1,keepdims=True)+strength)


def choose(dist,labels,base,strength):
    # Only the prespecified five visible geometric features choose spelling similarity.
    scores=[np.mean((weighted(dist,labels,base,b,True,strength)[:,:5]-labels[:,:5])**2)
            for b in BANDWIDTHS]
    return BANDWIDTHS[int(np.argmin(scores))]


class Reader:
    def __init__(self,examples):
        self.examples=examples
        self.labels=np.array([facts(r.triangle) for r in examples])
        self.base=(self.labels.sum(axis=0)+.5)/(len(examples)+1)
        omit_self=(self.labels.sum(axis=0)-self.labels+.5)/len(examples)
        self.bandwidth=choose(distances(examples,examples),self.labels,omit_self,1.)

    def forecast(self,queries,bandwidth=None):
        base=np.broadcast_to(self.base,(len(queries),len(self.base)))
        return weighted(distances(queries,self.examples),self.labels,base,
                        self.bandwidth if bandwidth is None else bandwidth)


def analysis(data):
    outcomes=defaultdict(list)
    spelling_counts=defaultdict(int)
    unseen=defaultdict(list)
    sample_sizes=defaultdict(int)
    for exp,chains in CHAINS.items():
        for chain in chains:
            fixed=Reader(data[exp,chain,1,"d"])
            for gen in range(2,11):
                prior=data[exp,chain,gen-1,"d"]
                early=data[exp,chain,gen,"d"][:12]
                cutoff=early[-1].submitted
                rows=[r for r in data[exp,chain,gen,"s"] if r.submitted>cutoff]
                if not rows:
                    raise ValueError(f"No strictly subsequent static responses for {chain}, generation {gen}")
                old=Reader(prior)
                early_labels=np.array([facts(r.triangle) for r in early])
                adapt_band=choose(distances(early,early),early_labels,old.forecast(early),2.)
                inherited=old.forecast(rows)
                updated=weighted(distances(rows,early),early_labels,inherited,adapt_band,strength=2.)
                predictions={"marginal":old.forecast(rows,"prior"),"old exact":old.forecast(rows,"exact"),
                             "old spelling":inherited,"old plus 12":updated,
                             "new 12 only":Reader(early).forecast(rows),"fixed first":fixed.forecast(rows)}
                truth=np.asarray([facts(r.triangle) for r in rows])
                keys={r.word for r in prior}
                for window in (["all","late"] if gen>=8 else ["all"]):
                    unseen[exp,chain,window].append(np.mean([r.word not in keys for r in rows]))
                    sample_sizes[exp,window]+=len(rows)
                    for name,prob in predictions.items():
                        outcomes[exp,chain,window,name].append(np.mean((prob-truth)**2/2,axis=0))
                spelling_counts[exp,str(old.bandwidth)]+=1
    for exp,chains in CHAINS.items():
        for window in ("all","late"):
            print("Experiment",exp,window,"test names",sample_sizes[exp,window],
                  "unseen fraction",round(np.mean([np.mean(unseen[exp,c,window]) for c in chains]),5))
            print("Reader: mean priced loss per 1000 offers on five visible features / size / hidden order")
            for name in ("marginal","old exact","old spelling","old plus 12","new 12 only","fixed first"):
                # Equal weight per chain and generation; users choose one of five questions uniformly.
                pooled=np.mean([np.mean(outcomes[exp,c,window,name],axis=0) for c in chains],axis=0)
                print(name,*(f"{1000*z:.3f}" for z in (np.mean(pooled[:5]),pooled[4],pooled[5])))
        print("Source-only leave-one-out scale counts",
              {k[1]:v for k,v in spelling_counts.items() if k[0]==exp})


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory",type=Path)
    analysis(load(parser.parse_args().directory))


if __name__=="__main__":
    main()
