"""Executable checks of the trade ecology, inherited evidence and nulls."""
from lagoon import *
from harvest import test_set,price


def check():
    n = 3
    raw = world(n,200)
    compare = world(n,200,language=1)
    # A passive orthogonal relabeling of the same traits and agent weights.
    a = start(n,1)
    b = clone(a)
    b.reward[:] = a.reward@rotation(n).T@rotation(n+100003)
    keep = Terms(birth=0.,flood=0.)
    z = play(a,raw,keep,0,200)
    np.testing.assert_allclose(z,play(b,compare,keep,0,200))
    np.testing.assert_allclose(a.memory,b.memory,atol=1.e-9)
    # Reversal cancels for the reader of the identical cue (noise also reversed
    # in the pricing test because the primitive observations are shared).
    v = a.reward[:12]
    g = test_set(5,'orient')
    np.testing.assert_allclose(price(v,g),price(-v,g))
    # No mutation: descend only from initial types. Neutral succession is
    # invariant to private income and social effects, conditional on shocks.
    a = start(n,-1)
    b,c = clone(a),clone(a)
    p = Terms(neutral=1,variation=0.,learning=0)
    play(b,raw,p,0,200)
    play(c,raw._replace(income=raw.income[:,::-1].copy()),p._replace(reinvest=.1),0,200)
    for name in ('rate','reader','family','explore','age','reward'):
        np.testing.assert_array_equal(getattr(b,name),getattr(c,name))
    np.testing.assert_allclose(b.reward,a.reward[b.family],atol=1.e-7)
    # All seeds have exactly zero experience, even when one parent displaces itself.
    reset = start(n,1)
    play(reset,raw,Terms(birth=1.),0,1)
    assert reset.depth.min()==1==reset.depth.max()
    assert np.max(abs(reset.memory))==0 and np.max(abs(reset.slope))==0
    # Every adult and all plant-day tallies accounted for.
    h = start(n,1)
    data = play(h,raw,Terms(),0,200)
    np.testing.assert_allclose(data[10:].sum(),1.)
    assert abs(data[3]-(data[10:]@raw.traits[:,2]))<1.e-8
    # Exact intervention: two tables receive only income. Remove taste entirely.
    h = start(n,2)
    i = clone(h)
    i.reward[:] *= -1
    assert np.array_equal(play(h,raw,keep,0,200),play(i,raw,keep,0,200))
    print('rotation, reversals, neutral lineages, newborns, accounting, direct returns OK')


if __name__=='__main__':
    check()
