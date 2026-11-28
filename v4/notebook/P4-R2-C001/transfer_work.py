"""Exact work-to-work transfer and the cost of a finite repertoire."""
from collections import deque
from itertools import combinations, product

import sympy as sp

from partial_return import partitions

Q = sp.Rational


def resistance(edges, weights, target, size):
    """Minimum old work loss at unit disagreement on a new work order."""
    adj = [set() for _ in range(size)]
    lap = sp.zeros(size)
    for (a,b),rate in zip(edges,weights):
        if rate == 0:
            continue
        adj[a].add(b)
        adj[b].add(a)
        lap[a,a] += rate
        lap[b,b] += rate
        lap[a,b] -= rate
        lap[b,a] -= rate
    s,t = target
    todo = [s]
    component = {s}
    for a in todo:
        for b in adj[a]-component:
            todo.append(b)
            component.add(b)
    if t not in component:
        return sp.oo, None
    inside = list(sorted(component-{s,t}))
    z = sp.zeros(size,1)
    z[t] = 1
    if inside:
        voltages = -lap.extract(inside,inside).inv()*lap.extract(inside,[t])
        for a,pot in zip(inside,voltages):
            z[a] = pot
    energy = (z.T*lap*z)[0]
    assert min(z)>=0 and max(z)<=1 and energy>0
    return 1/energy,z


def wheel():
    pair = lambda t:(t%3,3+t%4)
    old = [pair(t) for t in range(6)]
    rates = [Q(1,6)]*6
    unseen = [resistance(old,rates,pair(t),7)[0] for t in range(6,12)]
    print("3- and 4-date cycles, new-job resistance at dates 6..11",unseen)
    weakest = 6+unseen.index(max(unseen))
    target = pair(weakest)
    r,p = resistance(old,rates,target,7)
    print("weakest date",weakest,"harmonic forecasts",list(p))
    assert sum(v*(p[a]-p[b])**2 for (a,b),v in zip(old,rates)) == 1/r
    # A receipt at the target has cost 16 per unit exposure and the old six
    # have unit cost. Dijkstra uses square roots of costs in this problem.
    options = old+[target]
    cost = [1]*6+[16]
    import heapq
    q = [(0,target[0],[])]
    seen = set()
    while q:
        length,u,path = heapq.heappop(q)
        if u in seen:
            continue
        seen.add(u)
        if u==target[1]:
            break
        for i,(v,w) in enumerate(options):
            if v==u or w==u:
                heapq.heappush(q,(length+int(sp.sqrt(cost[i])),w if u==v else v,path+[i]))
    spend = 12
    allocations = [0]*len(options)
    for i in path:
        allocations[i] = Q(spend,length)/sp.sqrt(cost[i])
    opt_r,_ = resistance(options,allocations,target,7)
    assert sum(c*w for c,w in zip(cost,allocations))==spend and opt_r==Q(length**2,spend)
    print("cheapest path",path,"resistance at budget",spend,opt_r,"allocations",allocations)


def short_tests():
    # Exhaust all deterministic binary-action schools with two states each.
    machines = list(product(list(product(range(2),repeat=2)),repeat=2))
    checked = 0
    for a,b in product(machines,repeat=2):
        work = []
        q = deque([(0,0,0)])
        reached = set()
        while q:
            i,j,k = q.popleft()
            if (i,j) in reached:
                continue
            reached.add((i,j))
            if k<=2:
                work.append((i,j+2))
            for action in range(2):
                q.append((a[action][i],b[action][j],k+1))
        for i,j in reached:
            assert resistance(work,[1]*len(work),(i,j+2),4)[0] < sp.oo
            checked += 1
    print("short-work generalization across",len(machines)**2,"ordered school pairs;",checked,"reachable pairs")


def state_charges():
    # Outcome chances after three different suffix tests. The stipulated
    # physical quarter-turn experiment has one extremal readout per axis.
    signatures = [sp.Matrix([Q(1,2)]*i+[v]+[Q(1,2)]*(2-i))
                  for i,v in product(range(3),(0,1))]
    best = {}
    for labs in partitions(6):
        groups = [[s for s,k in zip(signatures,labs) if k==g] for g in set(labs)]
        loss = 0
        for group in groups:
            mean = sum(group,sp.zeros(3,1))/len(group)
            loss += sum((s-mean).dot(s-mean) for s in group)/36
        count = len(groups)
        best[count] = min(loss,best.get(count,sp.oo))
    print("lower bound for 1 through 6 states",[best[i] for i in range(1,7)])
    print("charge below which no smaller school wins",min(best[n]/(6-n) for n in range(1,6)))


if __name__=="__main__":
    wheel()
    short_tests()
    state_charges()
