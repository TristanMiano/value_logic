"""P7-C012 · Codex GPT-6. Exact finite audit decision at renewal."""
from fractions import Fraction as F
from functools import lru_cache
from math import comb


def power(available,charge=F(1,200)):
    @lru_cache(None)
    def mass(n,k):
        return tuple(z**k*(1-z)**(n-k) for z in [F(2,25),F(18,25)])

    def risk(n):
        count=regret=F(0)
        for k in range(n+1):
            a,b=mass(n,k)
            count+=comb(n,k)*min(a,b)/2
            regret+=comb(n,k)*min(a/10,b/6)/2
        return count,regret

    @lru_cache(None)
    def future(n,k):
        # Unnormalized average regret with prior odds one. Error in
        # approving under p' costs 1/6, error in rejecting under p costs .10.
        # Return regret plus cost, number queried, and wrong decision rate.
        a,b=mass(n,k)
        if a/10>b/6:
            stop=(b/12,F(0),b/2)
        else:stop=(a/20,F(0),a/2)
        if n==available:return stop
        x,y=future(n+1,k),future(n+1,k+1)
        prob=(a+b)/2
        more=(prob*charge+x[0]+y[0],prob+x[1]+y[1],x[2]+y[2])
        return stop if stop[0]<=more[0] else more

    return risk(available),future(0,0)


if __name__=='__main__':
    print('N, min error, min loss before costs, optimal loss with costs, E queries, error')
    for j in range(13):
        r,z=power(j)
        assert z[0]<=r[1]+F(j,200) and z[0]<=F(1,20)
        print(j,*['%.8f'%x for x in (*r,*z)])
    # Reconstruct both worlds directly on rational masses.
    for law in [[45,5,45,5],[37,45,13,5]]:
        a,b,c,d=[F(v,100) for v in law]
        north=a+b/5+4*d/5
        assert north==F(1,2) and a+b/5==F(46,100)
        south_good=4*b/5/(1-north)
        first=(a+b/5-4*d/5)/2
        fine=(7*a/15+b-8*c/15)/2
        print(law,'audit probability',south_good,'advantage',first-fine)
        assert first-fine==F(4,15)-2*(b+d)/3
