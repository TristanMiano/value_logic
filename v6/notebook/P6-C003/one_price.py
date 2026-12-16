"""Best posterior forecast from a current price, including arbitrary codes in action mistakes."""
from fractions import Fraction as Q
from math import comb
from dual_run import *


def exact(n=6):
    w=[Q(comb(n,i),2**n) for i in range(n+1)]
    p=lambda b:1/(1+Q(2)**int(-b))
    total=lambda f:sum(w[i]*w[j]*f(i,j) for i in range(n+1) for j in range(n+1))
    med=total(lambda i,j:abs(p(i+j-n)-p(i-n//2)))
    best=sum(w[i]*min(sum(w[j]*abs(p(i+j-n)-p(i+k-n)) for j in range(n+1))
                     for k in range(n+1)) for i in range(n+1))
    assert best==med
    direct=total(lambda i,j:abs(p(i+j-n)-p(2*i-n)))
    print(n,'median minimum',med,float(best),'raw',float(direct))
    return float(best)


if __name__=='__main__':
    best=exact()
    if len(sys.argv)>1:
        for r in [SPLIT,PAIRS,JOINT,FACT,OTHER]:
            m,d,e=files(sys.argv[1],r)
            print(NAMES[r],'one-flip cost',ci(m[:,-1,1,1],digits=5),
                  'two prices',ci(d[:,-1,0,0],digits=5),
                  'readout',ci(d[:,-1,0,4],digits=5),
                  'init readout',ci(d[:,0,0,4],digits=5))
            if r in [SPLIT,PAIRS,JOINT,OTHER]:
                lo=best-(1-m[:,-1,0,2])-d[:,-1,0,0]
                print('advantage lower bound',ci(lo,digits=5),wilson(lo>0))
            print('mixed versus one',ci(m[:,-1,3,1]-m[:,-1,1,1],digits=5))
            print('mean strict cross',ci(e[:,-1,7],digits=4))
