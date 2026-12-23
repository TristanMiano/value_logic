"""Rational vertex check for independent noisy decoders."""
from fractions import Fraction as F
from itertools import product
from verify import require


def least(x,y,z):
    # Expected minimum of x, y+U and z+V for U,V iid U(0,1).
    d=max(F(0),x-max(y,z))
    return (x-(max(F(0),x-y)**2+max(F(0),x-z)**2)/2
            +d**3/3+abs(y-z)*d**2/2)


def loss(t,e):
    return sum(least(*(abs(s-t[(2*e+b)^j]) for j in (0,1,2)))
               for b,s in product(range(2),repeat=2))/4


if __name__=="__main__":
    values=[]
    for b,c,d in product(range(2),repeat=3):
        t=tuple(F(i,2) for i in (1,b+1,c,d))
        row=loss(t,0),loss(t,1)
        print(b+1,c,d,*row)
        values.extend(row)
    require(min(values)==F(59,192))
    print("vertex minimum OK")
