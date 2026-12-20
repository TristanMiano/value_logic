"""Independent per-sample score reconstruction. Check changed basis for all writable ranks."""
import numpy as np
from pathlib import Path
import sys
from heritage import school,bank,gather
from maturation import split


def replay(src,archive,mode):
    with np.load(archive/'scratch'/(mode+'.npz')) as z:
        ga = z['genomes']
        tags = list(z['names'])
    early = mode=='brood0'
    i = 0 if early else 400
    n = 12 if early else 14
    fit = bank(src,n,i)
    x,z,y = gather(src,n,i,'a')
    X = x/fit[0]
    Y = z/fit[1]
    data = gather(src,n,i,'practice')
    f,_,_ = school(fit,data)
    rng = np.random.default_rng(493)
    for name in ('free','steep','fixed','inverse','uniform'):
        g = ga[0,tags.index(name)]
        w,b,m = split(g,f)
        # Train mixtures directly and compare afterstate differences.
        a = np.linalg.lstsq(np.vstack([X,np.eye(X.shape[1])*np.sqrt(.15*np.mean((X*X).sum(0)))]),
                           np.vstack([Y@w,np.zeros((X.shape[1],2))]),rcond=None)[0]
        u = (data[0]/fit[0])@a
        np.testing.assert_allclose(f@w,u,atol=1.e-8)
        # Change basis, including normalization of learned channels.
        h = np.array([[1.,-1.],[.5,1.]])
        h = h/np.sqrt(np.mean((u@h)**2,0))
        l = np.linalg.solve(h,b)
        j = np.linalg.inv(h)@m@np.linalg.inv(h).T
        v = f@(w@h)
        print(name,'rank',np.linalg.matrix_rank(m),'writable',
              (m!=0).any(1).sum(),'->',(j!=0).any(1).sum())
        for _ in range(30):
            np.testing.assert_allclose(v@l,u@b,atol=1.e-8,rtol=1.e-8)
            where = rng.integers(len(f),size=64)
            answers = rng.normal(size=64)
            one,two = u[where],v[where]
            b = b+m@one.T@(answers-one@b)/len(one)
            l = l+j@two.T@(answers-two@l)/len(two)


if __name__=='__main__':
    replay(Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3])
