"""Refine the two cases where always teaching a missing judgment is excessive."""
from pathlib import Path
import sys
from preserve import Q,CAP,expectation,losses
from school import save


def adjust(p):
    n,mu = 128,Q(1,50)
    q = [Q(j,n) for j in range(n+1)]
    up = [(1-x)*mu/2 for x in q]
    teach = [Q(1)]*(n+1)
    for sweep in range(5):
        weights = [Q(1)]
        down = [Q(0)]
        cost = [losses(Q(0),p)[1]]
        for i in range(1,n+1):
            x,t = q[i],teach[i]
            add = (1-p)*x*(1-x)
            cost.append(losses(x,p)[1]+add*CAP*(t+t*t/2))
            down.append(x*mu/2+(1-mu)*x*(1-x)*(p+(1-p)*t))
            weights.append(weights[-1]*up[i-1]/down[i])
        average = expectation(weights,cost)/sum(weights)
        d = [Q(0)]
        for i in range(n):
            d.append((average-cost[i]+down[i]*d[i])/up[i])
        assert average == cost[n]-down[n]*d[n]
        # Bellman residual. Variable jobs always teach Y over X when
        # continuation values favor Y. Only flat assignments can need change.
        assert min(d[1:])>0
        regret = Q(0)
        update = teach[:]
        for i in range(1,n):
            shadow = d[i]*(1-mu)
            t = max(Q(0),min(Q(1),shadow/CAP-1))
            def bill(a):
                return a*(CAP-shadow)+CAP*a*a/2
            regret = max(regret,(1-p)*q[i]*(1-q[i])*(bill(teach[i])-bill(t)))
            # Round only the next policy, keeping exact evaluation and lower bound.
            update[i] = Q(round(10**10*t),10**10)
        yield dict(specific=float(p),step=sweep,average=float(average),gap_bound=float(regret),
                   n_partial=sum(t<1 for t in teach),first_cutoff=float(teach[1]),
                   last_changed=max([i for i in range(n) if teach[i]<1] or [0]))
        if regret<Q(1,10**19):
            break
        teach = update
    assert regret<Q(1,10**19)


if __name__=="__main__":
    save(Path(sys.argv[1])/"preserve_adjust.csv",
         (line for p in (Q(1,4),Q(1,2)) for line in adjust(p)))
