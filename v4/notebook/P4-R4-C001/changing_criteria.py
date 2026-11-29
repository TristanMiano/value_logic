"""Cross-valuations, revision budgets, and intermediate verification of a marginal charge."""
from fractions import Fraction as Q
from itertools import permutations, product
from random import Random

import numpy as np
from scipy.optimize import linprog

from bird_challenges import sample
from named_readers import evaluate


def cycles(matrix):
    """Simple directed cycles; an installation must change the current rule."""
    n=len(matrix)
    for length in range(2,n+1):
        for path in permutations(range(n),length):
            if path[0]==min(path):
                yield [matrix[i][j] for i,j in zip(path,path[1:]+path[:1])]


def potential(matrix,fee):
    n=len(matrix)
    values=[Q(0)]*n
    for _ in range(n-1):
        values=[max([values[j]]+[values[i]+matrix[i][j]-fee for i in range(n) if i!=j]) for j in range(n)]
    if not all(values[j]>=values[i]+matrix[i][j]-fee for i in range(n) for j in range(n) if j!=i):
        return None
    return values


def linear_fee(matrix):
    n=len(matrix)
    rows,bounds=[],[]
    for i,j in permutations(range(n),2):
        row=np.zeros(n+1)
        row[i],row[j],row[-1]=1.,-1.,-1.
        rows.append(row)
        bounds.append(-float(matrix[i][j]))
    result=linprog([0.]*n+[1.],A_ub=rows,b_ub=bounds,
                   bounds=[(None,None)]*(n+1),method="highs")
    assert result.success
    return result.fun


def check_cash_bound():
    rng=Random(4237)
    for _ in range(80):
        arr=[[Q(rng.randrange(-3,6),5) for _ in range(3)] for _ in range(4)]
        actual=max(sum(arr[t][s[t+1]]-arr[t][s[t]] for t in range(4)) for s in product(range(3),repeat=5))
        formula=max(arr[-1])-min(arr[0])+sum(max(a-b for a,b in zip(x,y)) for x,y in zip(arr,arr[1:]))
        assert actual==formula
    for _ in range(60):
        g=[[Q(rng.randrange(-10,11),10) for _ in range(4)] for _ in range(4)]
        cds=list(cycles(g))
        voluntary=max(min(c) for c in cds)
        transferable=max(sum(c)/len(c) for c in cds)
        assert voluntary<=transferable and potential(g,transferable) is not None
        assert potential(g,transferable-Q(1,1000)) is None
        assert abs(linear_fee(g)-float(transferable))<1e-8
    print("80 exact drift budgets and 60 cycle-mean prices also checked against a linear program")


def envelopes(samples):
    samples=sorted(samples)
    lo=sum((b-a)*va for (a,va),(b,_) in zip(samples,samples[1:]))
    hi=sum((b-a)*vb for (a,_),(b,vb) in zip(samples,samples[1:]))
    return lo,hi


def bird_example():
    labels,truth=sample()
    fold=np.arange(len(labels))%2==0
    answers=evaluate(fold,labels,truth,3)|evaluate(~fold,labels,truth,3)
    panels={name:np.array([answers[i][name] for i in range(len(labels))]).mean(axis=0)
            for name in ("best single","independent fixed")}
    cheap,rich=panels.values()
    standardized=lambda row:row[0]-.1*row[2]-.2*row[3]
    work=standardized(rich)-standardized(cheap)
    reads=rich[1]-cheap[1]
    low,high=.005,.030
    wtp=work/reads
    up,down=work-low*reads,high*reads-work
    best=(wtp-low)/(high-low)
    exact=lambda x:work*x-reads*(low*x+(high-low)*x*x/2)
    print("held-out extra work, extra reads, break-even marginal cost",work,reads,wtp)
    print("quoted value old-to-new and new-to-old, integrated full change, best share and extra payoff",
          up,down,exact(1.),best,exact(best))
    print("two-cycle bottleneck and mean",min(up,down),(up+down)/2)
    for degree in (1,2,4):
        price=lambda x:low+(high-low)*(x**degree)
        xs=[0.,1.]
        for queries in range(12):
            lo,hi=envelopes([(x,price(x)) for x in xs])
            assert lo-1e-12<=low+(high-low)/(degree+1)<=hi+1e-12
            if wtp<lo or wtp>hi:
                print("monotone curve power, midpoint observations, warranted net interval",
                      degree,queries,(work-reads*hi,work-reads*lo))
                break
            a,b=max(zip(xs,xs[1:]),key=lambda ab:(ab[1]-ab[0])*(price(ab[1])-price(ab[0])))
            xs=sorted([*xs,(a+b)/2])


if __name__=="__main__":
    check_cash_bound()
    bird_example()
