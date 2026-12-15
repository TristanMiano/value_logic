"""Independent rational check of the one-good-position renewal model."""
from fractions import Fraction as F
from itertools import product

quarter=F(1,4)
half=F(1,2)


def quote(p,q,U):
    value=[U[2*x+y] for x,y in product([0,1],repeat=2)]
    z=[]
    for a,b in zip(p,q):
        mass=[(a if x else 1-a)*(b if y else 1-b) for x,y in product([0,1],repeat=2)]
        z.append(sum(u*v for u,v in zip(value,mass)))
    return sum(max(v,half) for v in z)/2-max(half,sum(z)/2)


def law(u):
    return (half*(1+u),half*(1-u))


def net(b,w):
    return (w*b-b*b/2)/quarter


def check():
    e=law(1)
    U=(0,0,0,1)
    M=(0,half,0,1)
    count=0
    for j in range(-48,49):
        u=F(j,48)
        p=law(u)
        assert quote(p,e,M)==(1+u)/8
        A=quote(p,e,U)
        B=quote(p,e[::-1],U)
        assert (A,B)==(max(0,u)/4,max(0,-u)/4)
        for a in [F(j,10) for j in range(1,10)]:
            loss=a*(net(quarter,quarter)-net(A,quarter))-(1-a)*net(B,0)
            assert loss==(a*(1-max(0,u))**2+(1-a)*min(0,u)**2)/8
            for z in range(-23,24):
                h=F(z,24)
                c=(a*(1-max(0,h))**2+(1-a)*min(0,h)**2)/8
                for side in (1,2):
                    bids=[quarter,quarter]
                    bids[side-1]=quote(p,e,M)
                    refusal=[i+1 for i,bid in enumerate(bids) if bid<=(1+h)/8]
                    choice=refusal[0] if refusal else 0
                    costs=[loss,c+loss,c+loss]
                    costs[side]=c
                    assert costs[choice]==min(costs)
                    legacy=(A<=h/4) if h>0 else (B>-h/4)
                    assert (c if legacy else loss)==min(c,loss)
                    count+=1
    print('comparisons',count)


if __name__=='__main__':
    check()
