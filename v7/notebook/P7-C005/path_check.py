"""Exhaustive comparison with literal station service under all short histories."""
from itertools import product
from paths import serve, tape, read, state, probe, join, realize
import numpy as np


def words(n):
    for i in range(n+1):
        yield from product((-1,1),repeat=i)


def verify(k,h):
    count=0
    def answer(c,b,tail,role):
        nonlocal count
        count+=1
        x=serve(c,b,h+tail)[role]
        y=serve(c,b+1,h+tail)[role]
        return y!=x
    w,i=state(k,h)
    for c in range(1,k+1):
        a=tape(c,h)
        assert np.array_equal(a,read(c,w))
    q=probe(k,answer,True)
    assert q[0]==w
    assert count <= k+k.bit_length()
    count=0
    assert probe(k,answer)==(w,i)
    assert count <= k+2*k.bit_length()
    return count


if __name__=='__main__':
    for k in range(1,9):
        tests=0
        states=[(w,i) for w in words(k)
                for i in (range(len(w)+1) if len(w)<k else [None])]
        assert len(states)==k*2**k+1
        for v in states:
            h=realize(*v)
            assert state(k,h)==v
            verify(k,h)
            for x in (1,-1):
                assert join(k,v,state(k,(x,)))==state(k,h+(x,))
                assert join(k,state(k,(x,)),v)==state(k,(x,)+h)
        for h in words(10):
            verify(k,h)
            goal=state(k,h)
            for j in range(len(h)+1):
                assert join(k,state(k,h[:j]),state(k,h[j:]))==goal
                tests+=1
        print(k,len(states),tests)
