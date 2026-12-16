"""Reorder a single private archive, preserving every opportunity and receipt."""
from pathlib import Path
import argparse
import numpy as np
from compile_values import GRID, ALPHA, H, best, value, shifts, proposal
from meaning import PROB, CORNERS

ARMS = dict(priced=(.00006, 'table'), free=(0., 'table'),
            dear=(.00012, 'table'), founder=(.00006, 'founder'),
            raw=(.00006, 'plain'), sets=(.00006, 'sets'))


def ledger(seed):
    rng = np.random.default_rng([37027,seed])
    hits = (rng.random((3,24,len(GRID),3))<GRID).sum(axis=-1)
    paid = hits >= np.arange(1,4)[:,None,None]
    # First index the 72 original sweeps, then permute those same indices.
    ids = np.arange(72).reshape(3,24)
    shuffled = rng.permutation(6)
    block = ids.reshape(6,12)[shuffled]
    mix = ids.reshape(3,6,4).transpose(1,0,2).reshape(6,12)
    assert np.array_equal(np.sort(block.flat),np.sort(mix.flat))
    archive = paid.reshape(72,len(GRID))
    observations = np.stack([archive[index].mean(axis=1) for index in (block,mix)])
    assert np.allclose(observations[0].sum(axis=0),observations[1].sum(axis=0))
    return observations,shuffled//2


def schedule(seed, experience, arm):
    cost, style = ARMS[arm]
    state, scores, codes, records = [], [], [], []
    for epoch in range(7):
        rng=np.random.default_rng([937332,epoch,seed])
        data,names = proposal(rng,state,96)
        target = np.zeros((2,len(GRID))) if style=='founder' else value(state)
        if style!='plain':
            data=np.ascontiguousarray(data[:,CORNERS]) @ PROB.T
        if epoch<6:
            receipt = experience[epoch]
            if style in ('table','founder'):
                data=np.vstack([data, PROB @ receipt[CORNERS]])
                names.append('t')
            target[1]+=H*shifts(receipt)
        state,code,earn = best(state,data,names,target,cost,True,ALPHA,H)
        scores.append(value(state))
        codes.append(code)
        records.append([len(state),sum(s.typed for s in state),
                        sum(s.word=='t' for s in state),earn])
    return scores,codes,records


def store(work,arm):
    out,orders = [],[]
    for i in range(384):
        seed=315118+i
        book,k=ledger(seed)
        out.append([schedule(seed,page,arm) for page in book])
        orders.append(k)
    series={}
    for t,key in enumerate(('scores','code','records')):
        series[key] = np.array([[o[t] for o in person] for person in out])
    np.savez(work/f'cohort_{arm}.npz',orders=orders,**series)
    print(arm,flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('work',type=Path)
    p.add_argument('arms',nargs='*')
    args=p.parse_args()
    for a in args.arms or ARMS:
        store(args.work,a)
