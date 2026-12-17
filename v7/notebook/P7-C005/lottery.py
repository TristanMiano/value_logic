"""Pair each random utility with its negative. Solve 128 maps at once, exactly."""
from numba import njit
import numpy as np

MAPS=('finite','board','disc')
WORDS=2


@njit(cache=True)
def solve_cards(nodes,labels):
    m,k=labels.shape
    assert len(nodes)==m
    other=np.empty_like(labels)
    for u in range(m-1,-1,-1):
        side,lo,count,_=nodes[u]
        for j in range(k):
            if side==0:
                other[u,j]=~labels[u,j]
                continue
            a=labels[lo,j]
            b=other[lo,j]
            for h in range(lo+1,lo+count):
                if side==1:
                    a|=labels[h,j]
                    b|=other[h,j]
                else:
                    a&=labels[h,j]
                    b&=other[h,j]
            labels[u,j]=a
            other[u,j]=b
    return other


def decks(nodes,pay,marks,rng):
    terminal=nodes[:,0]==0
    end=np.ascontiguousarray(marks[terminal])
    codes=end.view('V'+str(end.shape[-1])).ravel()
    tags=np.unique(codes,return_inverse=True)[1].ravel()
    scores=np.unique(pay[terminal,2],return_inverse=True)[1].ravel()
    groups=[np.arange(len(codes)),tags,scores]
    labels=np.zeros((len(nodes),len(groups)*WORDS),dtype=np.uint64)
    for j,group in enumerate(groups):
        choices=rng.bit_generator.random_raw((int(group.max())+1,WORDS))
        labels[terminal,j*WORDS:(j+1)*WORDS]=choices[group]
    other=solve_cards(nodes,labels)
    def pop(z):
        return np.bitwise_count(z).reshape(len(nodes),len(groups),WORDS).sum(-1)
    totals=pop(labels)+pop(other)
    return totals/(64*WORDS)-1.,np.array([len(g) if j==0 else int(g.max())+1 for j,g in enumerate(groups)])


def check():
    from forest import sample,trees
    for n in (8,12):
        x=sample(n,5,0,5,5,103+n)[0]
        nodes,pay,_,_,clock,marks=trees(x,identify=True)
        terminal=nodes[:,0]==0
        raw=marks[terminal]
        levels=((raw[:,:,None]>>(2*np.arange(4))[None,None,:])&3).astype(int)
        assert np.array_equal((levels-1).sum((1,2)),pay[terminal,2])
        rng=np.random.default_rng(443+n)
        seed=rng.bit_generator.random_raw((len(nodes),2))
        x=seed.copy()
        y=solve_cards(nodes,x)
        for u in range(len(nodes)-1,-1,-1):
            side,lo,count,_=nodes[u]
            if side==0:
                assert (seed[u]==x[u]).all() and (~seed[u]==y[u]).all()
            else:
                op=np.max if side>0 else np.min
                for z in (x,y):
                    a=np.unpackbits(z[lo:lo+count].view(np.uint8),axis=1)
                    assert np.array_equal(op(a,axis=0),np.unpackbits(z[u].view(np.uint8)))
        w,g=decks(nodes,pay,marks,rng)
        assert (w[terminal]==0).all()
        print(n,'finite assignment check',g)


if __name__=='__main__':
    check()
