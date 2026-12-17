"""Check public lotteries against direct policy/utility calculations."""
import numpy as np
from itertools import product
from announce import independent,known,delayed,derivative,G
from forest import trees,sample


def check():
    nodes=np.zeros((15,4),dtype=np.int32)
    for u in range(7):
        nodes[u,:3]=(1 if u not in (1,2) else -1,2*u+1,2)
    cards=np.array(list(product([-1,1],repeat=8)),dtype=float)
    a=cards.reshape(-1,2,2,2).max(-1)
    b=a.min(-1)
    c=b.max(-1)
    assert abs(c.mean()-independent(nodes)[0])<1.e-10
    # First override the game with safety or a risk steered by White.
    nodes=np.zeros((5,4),dtype=np.int32)
    nodes[0,:3]=(1,1,2)
    nodes[1,:3]=(-1,3,2)
    turns=np.array([0,1,1,2,2])
    pay=np.zeros((5,G))
    pay[3,:2]=[1,-1]
    pay[4,:2]=[-1,1]
    for q in np.linspace(0,1,21):
        draw=known(nodes,pay,q)[:,:2].mean(1,keepdims=True)
        r,s=[delayed(nodes,turns,draw,q,t,False)[0][0,0] for t in (1,2)]
        assert np.isclose(s-r,q*(1-q)/2)
    # Derivative for all turns, with forced moves and passes.
    for n in (8,12):
        x=sample(n,24,0,6,6,1301+n)[0]
        g,y,_,_,h=trees(x,timing=True)
        d=13
        k,c=derivative(g,known(g,y,0.),h,len(x),d)
        np.testing.assert_allclose(k[:len(x),0],(c[:,:,1]*(-1.)**np.arange(d)).sum(1),atol=1.e-7)
        eps=1.e-6
        draw=known(g,y,eps).reshape(len(g),G//2,2).mean(-1)
        v=np.stack([delayed(g,h,draw,eps,t,False)[0][:len(x)] for t in range(d+1)],1)
        skill=-np.diff(v,axis=1)/eps*(-1.)**np.arange(d)[None,:,None]
        np.testing.assert_allclose(skill,c,atol=.0004)
    print('All 256 binary assignments, safety game and 48 derivative profiles OK')


if __name__=='__main__':
    check()
