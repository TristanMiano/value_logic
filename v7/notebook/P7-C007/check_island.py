"""Implementation checks independent of the primary fresh contrasts."""
import argparse
import json
from pathlib import Path
import numpy as np
from barriers import check
from counterproof import check_both
from island import react,issue,basis,TASKS
from quay import Trader,keep,unit,closure
from dock import C4

BASE = Path(__file__).resolve().parent


def match(file,folder,dual=False):
    data = json.loads(file.read_text(encoding='utf-8'))
    z = np.load(folder/'scratch'/('island_'+data['task']+'.npz'))
    g = z['pop'][data['index'],-1]
    stored = np.array([[float.fromhex(v) for v in row] for row in data['genes']])
    assert data['gen']==z['gens'][-1] and data['key']==z['key']
    assert data['seed']==z['seeds'][data['index']]
    assert np.array_equal(stored,g)
    chk = check_both if dual else lambda x:check(x,True)
    chk(data)
    # Negative control. Incorrect signs should be caught even with a legal genome.
    data['lower'].reverse()
    data['upper'].reverse()
    try:
        chk(data)
    except ArithmeticError:
        return
    raise AssertionError('wrong boxes were accepted')


def direct(g,mix,rng):
    q = basis(mix)
    agent = Trader(g,mix)
    raw = np.tanh(g[:,:,0])
    state = agent.start[:,None,:]
    for _ in range(12):
        r,s,h = rng.normal(size=3)
        flag = float(rng.integers(2))
        obs = issue(q,flag,r,s,h)
        inp = np.array([flag,flag*r,flag*s,h])
        state = agent.step(state,inp[None])
        for i,x in enumerate(g):
            z = np.empty(4)
            react(x,raw[i],obs,z)
            raw[i] = z
        np.testing.assert_allclose(state[:,0,:],raw@q,atol=1e-11)
    x = unit(rng.normal(size=(80000,4)))
    expected = C4*unit(state[:,0])
    got = np.sign(raw@q@x.T)@x/len(x)
    np.testing.assert_allclose(expected,got,rtol=0.,atol=.01)
    physical = np.empty_like(raw)
    bids = []
    opp = []
    for s in [-1,1]:
        for h in [-.65,.65]:
            for p in [0,-1]:
                for i,genome in enumerate(g):
                    w = np.tanh(genome[:,0])
                    for r in (1,1,1,1,1,1,p):
                        w = np.tanh(genome[:,1]+genome[:,2:6]@w+genome[:,6:10]@q@[1,r,s,h])
                    physical[i] = w@q
                (bids if p==0 else opp).append(physical@[-.35,1.,0.,0.]>0)
    results = closure(agent)
    assert np.array_equal(results['after'],np.mean(bids,axis=0))
    assert np.array_equal(results['against'],np.mean(opp,axis=0))


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('coast',type=Path)
    p.add_argument('pilot',type=Path)
    a = p.parse_args()
    match(BASE/'islander.json',a.pilot)
    match(BASE/'pair.json',a.coast,True)
    rng = np.random.default_rng(77001)
    for name in ['open','slow','close','care','mixedOpen','mixedPeg','current']:
        z = np.load(a.coast/'scratch'/('island_'+name+'.npz'))
        direct(z['pop'][:24,-1],TASKS[name][-1],rng)
    print('genomes, interval inclusions, corrupted witnesses, orders, rotations and payoffs passed')
