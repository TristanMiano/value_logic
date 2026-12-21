"""Exploratory reuse of 422xxx proposals after the gate forecast missed.

Only the binary roster is varied. New payment histories come from the same
random streams, not an additional prospective block.
"""
import sys
from pathlib import Path
import numpy as np
from privacy import M, DIR, archive, decision, child, save_means, MINIMUM


def members(seed, grid):
    def rng(i):
        return np.random.default_rng(child(seed, 973, 2, i))
    g = rng(0)
    law = g.dirichlet(np.full(2, DIR), size=(M, 2))
    rows = g.multinomial(grid, law)/grid if grid else law
    rows[:4] = [[[1,0], [0,1]], [[1,0], [1,0]], [[.5,.5],[0,1]], [[1,0],[.5,.5]]]
    joint = np.einsum('ij,njk->nik', np.array([[87,13],[13,87]]), rows)/200.
    if grid == 32:
        from privacy import roster, prospects
        probs = prospects(roster(rng(0),2))[0].reshape(-1,2,2)
        assert np.array_equal(probs, joint)
    true = np.stack([joint[:,1]-4*joint[:,0], joint[:,0]-4*joint[:,1]])
    max_pay = np.maximum(0,true).sum(-1)
    privacy = np.minimum(*rows.transpose(1,0,2)).sum(-1)/2
    both = (max_pay>=MINIMUM).all(0)
    g = rng(2)
    training = archive(g,2048,8,joint.reshape(M,-1))
    _, accept = decision(training,2048)
    chosen, ordinary = decision(training.sum(1,keepdims=True),16384)
    # A more conservative pooled pilot: require the empirical estimate to
    # exceed the price by one standard error. No confidence claim.
    acts = chosen[:,0]
    expected = np.maximum(0, training.sum(1)).sum(-1)/16384
    # Given n trials and sum of actions' gains, recover the second moment by
    # replaying the identical archive before subtracting gains and costs.
    raw = rng(2).multinomial(2048,joint.reshape(M,-1),size=(2,8,M)).reshape(2,8,M,2,2).sum(1)
    obs = np.stack([raw[0,:,1]+16*raw[0,:,0], raw[1,:,0]+16*raw[1,:,1]])
    variance = ((obs*acts).sum(-1)/16384-expected**2).clip(min=0.)
    margin = expected-np.sqrt(variance/16384)
    buyers = [ordinary[:,0], accept.sum(1)>=6, margin>MINIMUM,
              accept.sum(1)>=8, max_pay>=MINIMUM]
    order = rng(3).permutation(M)
    for name, yes in zip(('pool','screen','oneSE','all','oracle'),buyers):
        possible = order[yes.all(0)[order]]
        if len(possible):
            i = possible[np.argmax(privacy[possible])]
            qualified = both[i]
            loss = privacy[i]
            surplus = max_pay[:,i].mean()-MINIMUM
        else:
            qualified = 0.
            loss = surplus = 0.
        yield dict(seed=seed, grid=grid, criterion=name, contracts=len(possible)>0, qualified=qualified,
                   privacy=loss, best_use=surplus, levels=((abs(max_pay.min(0)-MINIMUM))<.01).sum())


def run(out):
    rows = [r for k in (16,32,64,256,0) for s in range(422000,422256)
            for r in members(s,k)]
    save_means(out,'resolution',rows,('grid','criterion'))


if __name__ == '__main__':
    run(Path(sys.argv[1]))
