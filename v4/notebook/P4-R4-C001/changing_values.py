"""What today's self gains or loses from a better-informed self with a different threshold."""
from fractions import Fraction as Q
from itertools import product


def worst_loss(p,t,s):
    if s>t:
        return max(Q(0),p-t)-(Q(0) if p<=s else (1-t)*(p-s)/(1-s))
    if s<t:
        return max(Q(0),p-t)-((s-t)*p/s if p<=s else p-t)
    return Q(0)


def pair_extremes(p,t,s,grid):
    # The closure includes both limiting actions at the successor's threshold.
    files = [(q,(q-t)*act) for q in grid for act in ([0,1] if q==s else [int(q>s)])]
    values = [v for q,v in files if q==p]
    for left,lv in files:
        for right,rv in files:
            if left<p<right:
                values.append(((right-p)*lv+(p-left)*rv)/(right-left))
    return min(values),max(values)


def experiment(p,positive_good,positive_bad):
    for g,b in [(positive_good,positive_bad),(1-positive_good,1-positive_bad)]:
        probability = p*g+(1-p)*b
        yield probability,p*g/probability


def contracts(files,t,s,fee):
    prior = sum(w*q for w,q in files)
    acts = sorted({q>=s for _,q in files})
    result = {method:[Q(0),Q(0),Q(0)] for method in ("blind","one bit","select review","full")}
    for act in acts:
        bundle=[(w,q) for w,q in files if (q>=s)==act]
        mass=sum(w for w,q in bundle)
        mean=sum(w*q for w,q in bundle)/mass
        simple=max(0,mean-t)
        detailed=sum(w*max(0,q-t) for w,q in bundle)/mass
        for method,data in result.items():
            buy = method=="full" or (method=="select review" and detailed-simple>fee)
            for w,q in bundle:
                action = act if method=="blind" else (q>=t if buy else mean>=t)
                data[0] += w*(q-t)*action
                data[1] += w*(q-s)*action
                data[2] += w*buy
        print("recommend approve",act,"mass, posterior, price of details",mass,mean,detailed-simple)
    print("prior",prior,"predecessor and successor immediate",max(0,prior-t),max(0,prior-s))
    for method,(old,future,reads) in result.items():
        print(method,"old gross, future gross, paid, old net",old,future,reads,old-fee*reads)


def main():
    grid = [Q(i,10) for i in range(11)]
    checked = 0
    for p,t,s in product(grid,grid[1:-1],grid[1:-1]):
        low,high=pair_extremes(p,t,s,grid)
        assert low==max(0,p-t)-worst_loss(p,t,s)
        assert high==p*(1-t)
        checked += 1
    print("binary envelopes against all grid-supported two-message laws",checked)
    p,t,s=Q(11,20),Q(3,5),Q(2,5)
    for accuracy in (Q(11,20),Q(3,4)):
        files=list(experiment(p,accuracy,1-accuracy))
        print("accuracy, posteriors, old and future delegated payoff",accuracy,files,
              *(sum(w*(q-cost) for w,q in files if q>=s) for cost in (t,s)))
    files = list(zip((Q(1,5),Q(3,10),Q(3,10),Q(1,5)),(Q(3,20),Q(9,20),Q(29,50),Q(17,20))))
    contracts(files,t,s,Q(1,25))
    # Genuine disagreement even after full state revelation in the middle state.
    weights=(Q(3,10),Q(4,10),Q(3,10))
    old,new=(2,-1,-2),(2,1,-2)
    for u in (old,new):
        default=max(0,sum(w*x for w,x in zip(weights,u)))
        delegated=sum(w*x for w,x,y in zip(weights,u,new) if y>0)
        print("three states, own prior-optimal payoff and delegation",default,delegated)


if __name__=="__main__":
    main()
