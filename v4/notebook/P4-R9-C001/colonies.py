"""Can an old choice make a new reason through the infrastructure its holders build?"""
from math import atanh, sqrt, tanh


def root(coupling):
    if coupling<=1:
        return 0.
    lo,hi=0.,1.
    for _ in range(60):
        m=(lo+hi)/2
        if tanh(coupling*m)>m:
            lo=m
        else:
            hi=m
    return (lo+hi)/2


def step(left,right,coupling,contact,revision):
    def update(x,y):
        return (1-revision)*x+revision*tanh(coupling*((1-contact)*x+contact*y))
    return update(left,right),update(right,left)


def main():
    for k in (.7,1,1.2,2,4):
        if k<=1:
            print("response",k,"unique unbiased fixed point")
            continue
        critical=sqrt(1-1/k)
        stable=(1-atanh(critical)/(k*critical))/2
        exists=(1-1/k)/2
        print("response",k,"within-site equilibrium",round(root(k),6),
              "max contacts for stability / existence",round(stable,6),round(exists,6))
        for c in (stable*.95, (stable+exists)/2, exists+.03):
            v=root(k*(1-2*c))
            if v>0:
                assert abs(step(v,-v,k,c,.8)[0]-v)<1e-12
            # Tiny same-sign perturbation of the two colony means, 1,000 revision dates.
            pair=(v+.001,-v+.001)
            for _ in range(1000):
                pair=step(*pair,k,c,.8)
            print("  contact",round(c,6),"opposed starting root",round(v,6),
                  "after perturbation",*(round(n,6) for n in pair))
    flip_threshold=.6/(.6+tanh(2*.6))
    print("onetime replacement of home infrastructure: critical revision fraction",flip_threshold)
    for revision in (.3,.6):
        first=(1-revision)*.6+revision*tanh(-1.2)
        m=first
        for _ in range(100):
            m=(1-revision)*m+revision*tanh(2*m)
        print("  revision",revision,"first/final mean",round(first,6),round(m,6))


if __name__=="__main__":
    main()
