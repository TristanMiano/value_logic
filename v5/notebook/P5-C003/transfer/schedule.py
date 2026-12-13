"""Discover a sufficient panel from the price oracle alone and test full play."""
import sys
from curves import *


def profile(problem,ordered=False):
    # The procedure has access to prices, labels of available moves and,
    # only for the ordered strategy, their stage. Complete functions
    # are used inside the oracle and for checking after the schedule.
    memo={}
    def ask(t):
        if t not in memo:
            memo[t]=[tuple(price(v,t) for v in q) for q in problem.q]
        return memo[t]
    def split(l,h,states):
        x,y=ask(l),ask(h)
        todo=[]
        for i in states:
            a,b=x[i],y[i]
            if max(u+v for u,v in zip(a,b))<max(a)+max(b):
                todo.append(i)
        if not todo:
            return []
        if ordered:
            top=max(problem.g.step[i] for i in todo)
            fixed=[i for i in todo if problem.g.step[i]==top]
        else:
            m=(l+h)/2
            mid=ask(m)
            fixed=[i for i in todo if all(u+v==2*w for u,v,w in zip(x[i],y[i],mid[i]))]
        assert fixed
        interior=set()
        for i in fixed:
            lines=((a,b-a,j) for j,(a,b) in enumerate(zip(x[i],y[i])))
            interior.update(l+a*(h-l) for a,_,_,_ in hull(lines) if a)
        assert interior
        seq=[l]+sorted(interior)+[h]
        additional=[z for a,b in zip(seq,seq[1:]) for z in split(a,b,todo)]
        return sorted(interior|set(additional))

    actual=[ZERO]+split(ZERO,ONE,range(problem.g.n))+[ONE]
    assert actual==cuts(problem.f)+[ONE]
    assert set(cuts([p for q in problem.q for p in q]))<=set(actual)
    assert len(memo)<=(len(actual) if ordered else 2*len(actual)-2)
    return actual,len(memo)


def budget(problem,epsilon=F(1,100),mean=False):
    funcs=[problem.average] if mean else problem.f
    def visit(l,h,funcs):
        m=(l+h)/2
        active=[v for v in funcs if price(v,l)+price(v,h)-2*price(v,m)>epsilon]
        # Children cannot have a larger midpoint discrepancy than the
        # parent: the triangular kernels of curvature are nested.
        return 1+(visit(l,m,active)+visit(m,h,active) if active else 0)
    return 2+visit(ZERO,ONE,funcs)


def run(name):
    p=Exact(name)
    p.verify()
    points,z=profile(p,True)
    more,w=profile(p)
    assert points==more
    print(name,len(p.sites),len(points)-2,"knots",*map(str,points[1:-1]))
    print("changing positions / actions",sum(len(f)>1 for f in p.f),
          sum(len(f)>1 for q in p.q for f in q))
    print("inquiries ordered/unknown",z,w,"tol .01,.001 all / average",
          [budget(p,e,mode) for e in (F(1,100),F(1,1000)) for mode in (False,True)])
    for labels in (FULL,TRIPLE,(F(1,6),F(5,6)),tuple(points)):
        print("grid",len(labels),*map(str,labels),flush=True)
        s=max(b-a for a,b in zip(labels,labels[1:]))
        edge=max(labels[0],1-labels[-1])
        for kind in ("joint","nearest","splice"):
            if kind=="splice" and labels[0]!=0:
                continue
            loss=p.regret(labels,kind)
            if kind=="joint":
                assert loss[0]<=max(edge,s/4)
            if kind!="splice":
                assert loss[1]<=max(edge**2/2,s**2/8)
            if labels==tuple(points) and kind=="splice":
                assert loss[0]==0
            print(kind,loss[-1],str(loss[0]),str(loss[1]),*[f"{float(x):.10g}" for x in loss[2:-1]],flush=True)


if __name__=="__main__":
    for g in sys.argv[1:] or BOARDS:
        run(g)
