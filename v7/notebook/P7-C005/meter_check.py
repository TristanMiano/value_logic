"""Test the payoff engine and scorers independently of the state formula."""
import numpy as np
from meter import Site,Lab,check,audit
from paths import tape
from school import columns,train
from classes import probes,assess


def verify():
    for k in range(1,9):
        s=Site(k)
        assert len(s.go)==k*2**k+1
        rng=np.random.default_rng(78235+k)
        for j,role in enumerate(['take','park']):
            l=Lab(s,role,207+k+j,bundles=3)
            audit(s,l)
            for _ in range(120):
                w=bytes(rng.integers(5,size=rng.integers(41),dtype=np.uint8))
                h=tuple(t*2-1 for a in w for t in l.moves[a])
                qq=np.concatenate([tape(c,h) for c in range(1,k+1)])[:,j]
                assert l.counter()(w)==qq[l.select].astype(bool).tobytes()
            # Exact recovery by a supplied code. Check predictions for all
            # possible extensions by a search of the paired transition graph.
            ideal=columns(l.letters,[bytes([l.basic[j]])*n for n in range(k+1)],l.counter())
            assert check(l,ideal)[2]
            x,q=probes(s,10217,512)
            assert np.allclose(assess(l,ideal,x,q),[0,0,0,1])
            # Contrast reachability search with the blinded edge diagnostic.
            for mode in ('market','feedback'):
                caps=[100,800,2000]
                for cap,(m,cost,*_) in zip(caps,train(l.letters,l.counter(),mode,8,k,caps)):
                    assert cost<=cap
                    edge,_,ok,d=check(l,m,True)
                    assert (edge==1)==ok
                    assert (d==-1)==ok
    print('Direct bills, complete graphs, partial classifiers, external readout and budget checks passed.')


if __name__=='__main__':
    verify()
