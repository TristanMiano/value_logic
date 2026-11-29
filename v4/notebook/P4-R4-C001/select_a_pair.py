"""Minimax value of buying new readings after a discretionary two-channel filing."""
from itertools import product
from fractions import Fraction as Q

import numpy as np
from scipy.optimize import linprog

SIGNS = np.array(list(product((-1.,1.), repeat=2)))
H = SIGNS.prod(axis=1)
TERMINAL = np.array([H<0,H>0],dtype=float)


def distribution(x,j):
    return (1+x*SIGNS[:,0])*(1+j*SIGNS[:,1])/4


def oracle(prior, remaining, rates, fee):
    # Alpha vectors are expected success less fees conditional on each true pair.
    experiments = [(1+(2*s-1)*SIGNS[:,i])/2 for i,s in enumerate(rates)]
    def sub(mass,n):
        options = list(TERMINAL)
        if n:
            for plus in experiments:
                a = sub(mass*plus,n-1)
                b = sub(mass*(1-plus),n-1)
                options.append(a*plus+b*(1-plus)-fee)
        return max(options,key=lambda u:mass@u)
    return sub(prior,remaining)


def minimax(corners, n, rates, fee):
    payoffs = list(TERMINAL)
    for _ in range(100):
        # The least favorable prior is a mixture of the four compatible corners.
        scores = np.array(payoffs)@corners.T
        problem = linprog([0,0,0,0,1],A_ub=np.column_stack([scores,-np.ones(len(scores))]),
                          b_ub=np.zeros(len(scores)),A_eq=[[1,1,1,1,0]],b_eq=[1],
                          bounds=[(0,1)]*4+[(None,None)],method="highs")
        assert problem.success
        mixture = problem.x[:4]
        worst = mixture@corners
        best = oracle(worst,n,rates,fee)
        if best@worst <= problem.fun+1e-9:
            # Dual gives a randomized guaranteed policy (including adversarial filing).
            weights = -problem.ineqlin.marginals
            assert abs(sum(weights)-1)<1e-7
            assert (weights@scores).min() >= problem.fun-1e-7
            return problem.fun, worst, len(payoffs)
        payoffs.append(best)
    raise RuntimeError("constraint generation did not close")


def intervals(n, positives, negatives, rate=.75):
    residual = n-positives-negatives
    def bias(i):
        odds = (rate/(1-rate))**i
        return (odds-1)/(odds+1)
    return bias(positives-negatives-residual),bias(positives-negatives+residual)


def weak(bounds):
    a,b = bounds
    return max(a,min(0,b))


def check(x,j,depth,rates,fee):
    corners = np.array([distribution(a,b) for a,b in product(x,j)])
    val,prior,num = minimax(corners,depth,rates,fee)
    q = distribution(weak(x),weak(j))
    naive = q@oracle(q,depth,rates,fee)
    return val,naive,prior,num


def substitute_actions():
    # One success pays one; two overlapping interventions pay three quarters.
    corners = list(product((Q(1,2),Q(9,10)),repeat=2))
    actions = list(product((-1,1),repeat=2))
    def payoff(a,b,x,j):
        return (11+3*(a*x+b*j)-5*a*b*x*j)/16
    values = [[payoff(a,b,x,j) for x,j in corners] for a,b in actions]
    nature = [Q(27,32),0,0,Q(5,32)]
    chooser = [0,Q(1,16),Q(1,16),Q(7,8)]
    upper = max(sum(w*v for w,v in zip(nature,row)) for row in values)
    lower = min(sum(w*row[i] for w,row in zip(chooser,values)) for i in range(4))
    assert lower == upper == Q(203,256)
    assert max(row[0] for row in values) == Q(51,64)
    print('substitute actions, least-magnitude product value and true minimax', Q(51,64),lower)


def main():
    substitute_actions()
    one,two,three = [intervals(3,n,0) for n in (1,2,3)]
    for x,j in ((one,one),(one,two),(two,two),(two,three)):
        post=[(1+a*b)/2 for a,b in product(x,j)]
        print("intervals",x,j,"posterior interval",min(post),max(post))
        for n in (0,1,2,3,4):
            val,naive,_,rows = check(x,j,n,(.75,.75),.02)
            print("budget, minimax, product prior, oracle rows",n,round(val,7),round(naive,7),rows)
    designs = [((.5,.95),(.5,.95)),((.25,.85),(.1,.95)),((-.9,.45),(.4,.90)),
               ((.3,.98),(.6,.91)),((.2,.85),(.8,.95))]
    worst=(0,None)
    for x,j in designs:
        for rates in ((.75,.75),(.65,.85)):
            for fee in (0,.02,.07):
                for depth in (1,2,3,4):
                    val,v0,prior,_ = check(x,j,depth,rates,fee)
                    if v0-val>worst[0]:
                        worst=(v0-val,(x,j,rates,fee,depth,val,v0,prior))
    print("largest product-prior gap over 120 comparisons",worst)


if __name__ == "__main__":
    main()
