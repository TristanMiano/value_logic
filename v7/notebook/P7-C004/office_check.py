"""Verify maturity, receipts, role labels and exactly indistinguishable cash worlds."""
from office import *
from appointments import choose,make,play
from math import isclose


def check(work):
    g = np.random.default_rng(172)
    for _ in range(30):
        helper = g.uniform(.05,.55)
        price,b,delta,fee = g.uniform(-.30,.30),g.normal()*.2,g.normal()*.25,g.uniform()*.012
        edges = np.linspace(-BAND,BAND,20001)
        x = .5*(edges[:-1]+edges[1:])
        bids = [b,price,price+b+.11,price+helper,price-helper]
        fees = [0.,0.,fee,fee/2,fee/2]
        values = []
        for h,v in zip(bids,fees):
            fav = (x+h>0)
            p,c = demand(h,price)
            np.testing.assert_allclose(income(np.array(h),price),(p,c),atol=1.e-8)
            assert abs(fav.mean()-p)<.00006
            assert abs(np.mean(fav*(x+price))-c)<.00006
            values.append(c-v+delta*p)
        order = choose(delta,price,b,fee,0.,helper)
        assert order[0]==np.argmax(values)
    stream = np.load(work/'choice'/'g1.npz')['bids'][0]
    h,args,seed = make(1)
    # Three alternate interpretations agree on every input the selection
    # procedure sees under congruence. Recode only the first three.
    t = h[:,:3].sum(1)
    outputs = []
    for state in ('live','closed','benefit','gesture','honor'):
        outputs.append(panel(h,stream[:,:,0],state,1.)[0])
    np.testing.assert_allclose(outputs[0],outputs[3],atol=1.e-9)
    np.testing.assert_allclose(outputs[0],outputs[4],atol=1.e-9)
    np.testing.assert_allclose(outputs[0]-outputs[2]-t[:,None,None,None],0.,atol=1.e-9)
    assert np.max(abs(outputs[1]-outputs[0]))>.10
    # If the only buyer is fully informed and values only material
    # consequences, the free financial rule wins every strict comparison.
    for state in ('live','closed','adverse'):
        f = offers(h*0.,stream[:,:,0],state)
        assert f[OUTPUT.index('new')]==1.
        assert f[OUTPUT.index('drop')]==0.
    # No coded cue can affect choices when its incoming weights vanish.
    h,arg,seed = make(1,'payment')
    q,w = play(h,stream,SETTINGS['private'],arg,seed,days=300)
    assert q[0,COUNTS.index('correct')]==1.
    assert abs(q[0,COUNTS.index('error')])<1.e-12
    print('Independent integration, menus, coded equivalence and zero concern verified')


if __name__=='__main__':
    check(Path(sys.argv[1]))
