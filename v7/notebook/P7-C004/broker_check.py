"""Check rank-weight scoring by exhaustive grading, independent of the simulation."""
from itertools import combinations
import numpy as np
from broker import SIZES,MENU,arrange,compare,marks
from extremes import exact


def check():
    exact()
    rng=np.random.default_rng(700)
    for m in SIZES:
        a,b=rng.normal(size=(2,2,MENU))
        p,q=rng.normal(size=(2,2,MENU))
        p-=p.mean(-1,keepdims=True)
        q-=q.mean(-1,keepdims=True)
        h,t=arrange(a,b,m)
        g,s=arrange(p,q,m)
        scores,agree=[],[]
        for c in combinations(range(MENU),m):
            i=np.array(c)[h[:,:,c].argmax(-1)]
            j=np.array(c)[t[:,:,c].argmin(-1)]
            r=np.arange(2)
            scores.append(.5*(p[r,i]+q[r,i]+p[r,j]-q[r,j]))
            agree.append(.5*(i==np.array(c)[g[:,:,c].argmax(-1)])+
                         .5*(j==np.array(c)[s[:,:,c].argmin(-1)]))
        np.testing.assert_allclose(marks(h,t,[p,q],m)[:,0],np.mean(scores,(0,2)),atol=1.e-10)
        np.testing.assert_allclose(compare([(h,t),(g,s)],m)[:,0],np.mean(agree,(0,2)))
    print('Subset and retraining probabilities verified')


if __name__=='__main__':
    check()
