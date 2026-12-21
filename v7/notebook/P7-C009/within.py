"""P7-C009. After scoring, replay potential responses to all four linked histories."""
from itertools import product
from pathlib import Path
import sys
import numpy as np
from next_dose import (update, train, code, gap, assignment, torch, feedback, cards, POP,
                       FEE, COUNT, table)


def stats(choices, k):
    # [person, first-shock, second-shock, old/new decision]
    d,j = choices[...,0], choices[...,1]
    assert np.array_equal(d[:,:,0], d[:,:,1])
    assert np.isin(choices, [-1,1]).all()
    d = d[:,:,0]
    b = (j[:,:,1]-j[:,:,0])//2
    both = (d[:,0]!=d[:,1]) & (b.prod(1)==1)
    rev = b.prod(1)<0
    ac = k*(d[:,1]*b[:,1]-d[:,0]*b[:,0])/2
    actual = both & (ac==1)
    p = (ac.mean()+1)/2
    lower = max(0,4*p-3-rev.mean())
    assert actual.mean()+1e-12>=lower
    return dict(oracle_agreement=p,lower=lower,can_reverse=rev.mean(),
                direct=(d[:,0]!=d[:,1]).mean(),at_least_one=(abs(b).sum(1)>0).mean(),
                after_both=(abs(b).sum(1)==2).mean(), response_changes=(b[:,0]!=b[:,1]).mean(),
                fully_aligned=actual.mean(), fully_opposed=(both & (ac==-1)).mean())


def run(out,start,n):
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.use_deterministic_algorithms(True)
    torch.set_num_threads(1)
    rules = code(out)
    history = {k:[] for k in POP[:-1]}
    for lo in range(start,start+n,COUNT):
        keys = np.arange(lo,min(lo+COUNT,start+n))
        r,original,_ = assignment(keys)
        params = train(keys,16)
        c = cards(len(keys))
        with np.load(out/'scratch'/f'linked{lo}.npz') as f:
            record = f['forecasts']
        for i,label in enumerate(history):
            choices = []
            for u,v in product((-1,1),repeat=2):
                pair = np.tile([u,v],(len(keys),1))
                shock = feedback(np.zeros_like(pair),pair,r,label)
                p1 = update(params,c,0,shock[:,0])
                p2 = update(p1,c,1,shock[:,1])
                direct = gap(p1,c)[:,0].cpu().numpy()>FEE
                later = gap(p2,c)[:,1].cpu().numpy()>FEE
                match = original[:,0]==u
                assert np.array_equal(direct[match],record[match,i,0])
                choices.append(np.stack([direct,later],1))
            history[label].append(2*np.stack(choices,1).reshape(-1,2,2,2)-1)
    rows = []
    for label, parts in history.items():
        for k in (-1,1):
            rows.append(dict(population=label,sign=k,chosen=int(rules[label]==k),
                             **stats(np.concatenate(parts),k)))
    table(out,'linked_audit',rows)


if __name__ == '__main__':
    run(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
