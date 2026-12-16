"""Price of using present decision errors to encode a single future answer."""
import numpy as np
from math import exp2


def prob(k):
    return 1/(1+exp2(-k))


def costs(n):
    return [prob(n)-prob(7.5), .5-prob(7.5-n)]


def test():
    grid=np.arange(-7.5,8)
    for i in range(2):
        for n in [8,9,10,11,32 if i else 90]:
            for sign in [1,-1]:
                for r in [1,-1]:
                    b=sign*n*(1-i)
                    u=sign*r*n*i
                    v=[abs(prob(b)-prob(k-u)) for k in grid]
                    assert np.isclose(min(v),costs(n)[i],rtol=1e-13,atol=2e-16)
                    assert grid[np.argmin(v)]==7.5*np.sign(b+u)
    price=0
    for j,(m,i,n) in enumerate(sorted((m,i,n) for n in range(8,11) for i,m in enumerate(costs(n)))):
        price+=100*m/(32*36)
        print(i,n,round(m,7),round((31+j)/36,6),round((j+1)/(32*36),6),round(price,7))
    return price


if __name__=='__main__':
    test()
