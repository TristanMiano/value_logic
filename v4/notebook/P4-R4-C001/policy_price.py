"""Exact bounded-bonus price for a specified finite portfolio of investigation choices."""
from collections import namedtuple
from fractions import Fraction as Q
from scipy.optimize import linprog
import numpy as np
from directed_tests import THRESHOLD, TESTS, after, best_plan, solve

Rule = namedtuple("Rule","base slope cost")


def net(plan,b,d,fee):
    return b*plan.admission+d*plan.good_admission-fee*plan.reads


def halfspace(wanted,other,fee):
    return Rule(wanted.admission-other.admission,wanted.good_admission-other.good_admission,
                fee*(wanted.reads-other.reads))


def candidate(rules):
    """Eliminate the base payment in A*b+D*d>=C, then choose the slope nearest zero."""
    lowers,uppers,slopes = [],[],[]
    for A,D,C in rules:
        if A==0:
            slopes.append((D,C))
        else:
            (lowers if A>0 else uppers).append((C/A,D/A))
    for a,s in lowers:
        for b,t in uppers:
            slopes.append((s-t,a-b))
    lo,hi=Q(-1),Q(1)  # Full alignment at slope 1 supplies an admissible upper price.
    for coefficient,bound in slopes:
        if coefficient>0:
            lo=max(lo,bound/coefficient)
        elif coefficient<0:
            hi=min(hi,bound/coefficient)
        else:
            assert bound<=0
    assert lo<=hi
    d=max(lo,min(Q(0),hi))
    lower=max((c-s*d for c,s in lowers),default=None)
    upper=min((c-s*d for c,s in uppers),default=None)
    if lower is not None and upper is not None:
        assert lower<=upper
        b=(lower+upper)/2
    else:
        b=max(Q(0),lower) if lower is not None else min(Q(0),upper) if upper is not None else Q(0)
    return b,d


def cut_price(contexts,fee):
    targets={point:solve("customer",*point,fee) for point in contexts}
    constraints=set()
    passes=0
    while True:
        passes+=1
        b,d=candidate(constraints)
        new=set()
        for (prior,depth),target in targets.items():
            objective=lambda plan:net(plan,b,d,fee)
            other=best_plan(prior,depth,objective)
            if objective(other)>objective(target):
                new.add(halfspace(target,other,fee))
        if not new:
            return b,d,passes,targets
        assert not constraints.issuperset(new)
        constraints.update(new)


def children(prior):
    for good,bad in TESTS.values():
        mass,p1=after(prior,good,bad)
        _,p0=after(prior,1-good,1-bad)
        yield mass,p1,p0


def states(contexts):
    seen=set()
    stack=list(contexts)
    while stack:
        p,h=stack.pop()
        if (p,h) in seen:
            continue
        seen.add((p,h))
        if h:
            for _,p1,p0 in children(p):
                stack.extend(((p1,h-1),(p0,h-1)))
    return sorted(seen)


def bellman_lp(contexts,fee,targets):
    """Independent LP using value upper bounds for every experiment and action."""
    nodes=states(contexts)
    position={v:i+3 for i,v in enumerate(nodes)}
    count=3+len(nodes)  # intercept, slope, absolute slope, node values
    lhs,rhs=[],[]
    def add(items,bound):
        row=np.zeros(count)
        for i,x in items:
            row[i]+=float(x)
        lhs.append(row)
        rhs.append(float(bound))
    add([(1,1),(2,-1)],0)
    add([(1,-1),(2,-1)],0)
    for p,h in nodes:
        j=position[p,h]
        add([(j,-1)],0)
        if p>=THRESHOLD:
            add([(j,-1),(0,1),(1,p)],0)
        if h:
            for mass,p1,p0 in children(p):
                add([(j,-1),(position[p1,h-1],mass),(position[p0,h-1],1-mass)],fee)
    for point,t in targets.items():
        add([(position[point],1),(0,-t.admission),(1,-t.good_admission)],-fee*t.reads)
    obj=np.zeros(count)
    obj[2]=1
    solution=linprog(obj,A_ub=lhs,b_ub=rhs,bounds=[(None,None)]*count,method="highs")
    assert solution.success
    return solution.fun


def feature_unique(point,fee):
    for k in ("admission","good_admission","reads"):
        ends=[]
        for sign in (-1,1):
            plan=best_plan(*point,lambda z:(z.net("customer",fee),sign*getattr(z,k)))
            ends.append(getattr(plan,k))
        if ends[0]!=ends[1]:
            return False
    return True


def explore(name,contexts,fee):
    b,d,passes,targets=cut_price(contexts,fee)
    numeric=bellman_lp(contexts,fee,targets)
    assert abs(numeric-float(abs(d)))<1e-7
    print(name,"contexts",len(contexts),"base, slope price, cuts",b,d,passes,
          "unique customer features",all(feature_unique(point,fee) for point in contexts))
    for mix in (Q(0),Q(1,100)):
        base,slope=(1-mix)*b-mix*THRESHOLD,(1-mix)*d+mix
        losses=[]
        for point,target in targets.items():
            agent=best_plan(*point,lambda z:(net(z,base,slope,fee),-z.net("customer",fee)))
            losses.append(target.net("customer",fee)-agent.net("customer",fee))
        if mix:
            assert max(losses)==0
        print("mix, max loss under worst incentive tie",mix,max(losses))
    return b,d


def main():
    fee=Q(1,100)
    for depth in (1,2,3,4):
        explore("even prior cap "+str(depth),[(Q(1,2),depth)],fee)
    explore("eligible 10/11 cap 2",[(Q(10,11),2)],fee)
    explore("three priors",[(Q(1,2),3),(Q(4,5),2),(Q(10,11),2)],fee)
    explore("all decision states at and below cap 3",
            [q for q in states([(Q(1,2),3)])],fee)


if __name__=="__main__":
    main()
