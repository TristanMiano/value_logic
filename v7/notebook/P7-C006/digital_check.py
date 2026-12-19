"""Check small automata by independent dense signatures and direct recipe arithmetic."""
from prices_digital import discrete, transitions, controls, refine, forge, AXES, np, profile
from itertools import product


def test(seed,g,f,kind):
    _,m,_=forge(seed)
    q=2*g+1
    data=discrete(m,g)
    nxt,labels,classes,depth=profile(seed,g,f,kind,data,True)
    p=np.zeros(3)
    for _ in range(225):
        w=np.log((m@np.exp(p)).max(axis=1))
        p=w-w.mean()
    z=np.array(list(product(range(-g,g+1),repeat=2)))
    G=np.log(np.einsum('abc,nc->nab',m,np.exp((z*.6/g)@AXES.T+p)).max(axis=2))
    d=(G-p)@AXES*g/.60
    d[:,0]=f*z[:,0]+(1-f)*d[:,0]
    T=np.array(controls(g,kind),float)
    indices=np.floor(.5+T[:,None,:]+d).astype(int).clip(-g,g)
    assert np.array_equal(nxt,(indices+g)@np.array([q,1]))
    assert np.array_equal(labels,(z[:,0]>=0)*1)
    c=labels.copy()
    for i in range(1,len(depth)):
        sig=np.c_[c,c[nxt.T]]
        _,c=np.unique(sig,axis=0,return_inverse=True)
        assert c.max()+1==depth[i]
    assert np.array_equal(c[:,None]==c,classes[:,None]==classes)


if __name__=='__main__':
    for args in product([27,28,30],[4,8],[0.,.5,.98,.999,1.],['home','near','step','thin','tenth','single','fine']):
        test(*args)
    print("210 transition and partition checks passed")
