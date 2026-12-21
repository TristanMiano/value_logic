"""Direct verification of sign-only review, and of downstream effort."""
import sys
from pathlib import Path
from itertools import permutations,product
import numpy as np
from duel import preference
from evidence import table


def manual(truth,letters,ranks):
    n=len(truth)
    total=0
    for h in letters:
        for j in np.argsort(ranks[h]):
            total+=1
            if j==truth[h]:
                break
    return total+n*(n-len(letters))


def sign():
    g=np.random.default_rng(100012)
    checks=0
    for n in range(2,6):
        for perm in permutations(range(n)):
            for _ in range(14):
                a,b=[[g.permutation(n)+1 for h in range(n)] for r in range(2)]
                a,b=np.array(a),np.array(b)
                for r in (n-1,n):
                    letters=g.integers(n,size=r)
                    v=manual(perm,letters,a)-manual(perm,letters,b)
                    for coin in (-1,1):
                        assert preference(a,b,letters,np.array(perm),coin)==(np.sign(v) or coin)
                        checks+=1
    print('explicit decisions',checks)


def exact(n,k,p):
    return (n*p-1)/4*(n-k+1+k*(n-k)/(k+1))


def all_orders():
    count=0
    for n in range(2,7):
        for k in range(1,n+1):
            bad=[]
            for yes in (k-1,k):
                for order in permutations(range(n)):
                    passed=0; failed=0
                    for x in order:
                        if x<yes:
                            passed+=1
                        else:
                            failed+=1
                        if passed==k or failed>n-k:
                            break
                    bad.append(failed)
                    count+=1
            for correct in range(n+1):
                p=correct/n
                extra=np.mean(np.arange(1,n+1))-(p+(1-p)*np.mean(np.arange(2,n+1)))
                assert np.isclose(exact(n,k,p),np.mean(bad)*extra)
    print('explicit verdict orders',count)


def test(out):
    rows=[]
    for n in (32,64):
        data=np.load(out/'scratch'/f'guide_{n}.npz')
        truth=data['truth'];fit=data['found']
        for t,k in [('any',1),('half',n//2),('high',7*n//8)]:
            for j,method in enumerate(['whole','first']):
                hit=(fit[:,3,j]==truth).mean(1)
                rows.append(dict(size=n,rule=t,method=method,expected=exact(n,k,hit).mean()/n**2))
    table(out,'guide_analytic',rows)


if __name__=='__main__':
    sign()
    all_orders()
    test(Path(sys.argv[1]))
