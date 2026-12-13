"""Rational Bellman envelopes and actual policies for a continuum of draw prices.

Each function is a tuple of triples (left endpoint, intercept, slope).
At a discontinuous policy switch use the action from the right. At 1 use
the left limit. Policy *selection* at an old scalar price breaks exact
ties by the first move. Terminal ties in the game receive the score t.
"""
from fractions import Fraction as F
from bisect import bisect_right
from functools import cache

import numpy as np
from solve import Game


ZERO=F(0)
ONE=F(1)
HALF=F(1,2)
FULL=(ZERO,ONE)
TRIPLE=(ZERO,HALF,ONE)
BOARDS=("lines","count","gravity")


def idx(p,t):
    return bisect_right(p,t,key=lambda a:a[0])-1


def price(p,t):
    _,w,d=p[idx(p,t)]
    return w+t*d


def join(items):
    out=[]
    for t,w,d in items:
        if not out or out[-1][1:]!=(w,d):
            out.append((t,w,d))
    assert out[0][0]==0
    return tuple(out)


def hull(lines):
    # Intercept, slope, and the action attaining them.
    keep={}
    for w,d,i in lines:
        if d not in keep or keep[d][0]<w:
            keep[d]=(w,i)
    out=[]
    for d in sorted(keep):
        w,i=keep[d]
        while out:
            a,u,y,_=out[-1]
            if w+a*d<u+a*y:
                a=(u-w)/(d-y)
                break
            out.pop()
        if not out:
            a=ZERO
        if a<1:
            out.append((a,w,d,i))
    return out


def cuts(pp):
    return sorted({a for p in pp for a,*_ in p})


def combine(weight,pp):
    # Sparse change of slope and intercept at a child switch.
    bag={}
    for v,p in zip(weight,pp):
        u=h=ZERO
        for a,w,d in p:
            x,y=bag.get(a,(ZERO,ZERO))
            bag[a]=x+v*(w-u),y+v*(d-h)
            u,h=w,d
    u=h=ZERO
    out=[]
    for a in sorted(bag):
        x,y=bag[a]
        u,h=u+x,h+y
        out.append((a,u,h))
    return join(out)


def choose(pp,policy):
    # policy: (a,action index); evaluations may change further downstream
    jp=sorted(set(cuts(pp))|{a for a,_ in policy})
    def piece(a):
        p=pp[policy[idx(policy,a)][1]]
        return a,*p[idx(p,a)][1:]
    return join(map(piece,jp))


def optimal(pp):
    return tuple(x[:3] for x in hull((w,d,i) for i,p in enumerate(pp) for _,w,d in p))


def diff(f,v):
    pts=sorted(set(cuts((f,v)))|{ONE})
    worst=total=ZERO
    for a,b in zip(pts,pts[1:]):
        _,u,w=f[idx(f,a)]
        _,x,y=v[idx(v,a)]
        l=u-x+a*(w-y)
        h=u-x+b*(w-y)
        assert min(l,h)>=0
        total+=(l+h)*(b-a)/2
        worst=max(worst,l,h)
    return worst,total


def weighted(f,grid):
    return [price(f,x) for x in grid]


def switches(values,grid,joint=True):
    if len(grid)==1:
        return [(ZERO,0)]
    fr=[HALF]*(len(grid)-1)
    if joint:
        gaps=[b-a for a,b in zip(grid,grid[1:])]
        c=[ZERO]+[(v-u)/d for d,u,v in zip(gaps,values,values[1:])]+[ONE]
        edge=max(grid[0],1-grid[-1])
        rho=max(edge,max(gaps)/4)/max(2*edge,max(gaps))
        for i,(a,b) in enumerate(zip(c,c[1:])):
            if b-a>2*rho:
                v=rho/(b-a)
                if i:
                    fr[i-1]=1-v
                if i<len(gaps):
                    fr[i]=v
    return [(ZERO,0)]+[(a+(b-a)*v,i+1) for i,(a,b,v) in enumerate(zip(grid,grid[1:],fr))]


def splice(q,grid):
    # Only used on a grid including 0 and 1. Within each cell the fitted
    # move prices are affine. Resolve ties at switches to the right.
    assert grid[0]==0 and grid[-1]==1
    events=[]
    for l,h in zip(grid,grid[1:]):
        lines=[]
        for i,p in enumerate(q):
            u,v=price(p,l),price(p,h)
            m=(v-u)/(h-l)
            lines.append((u-l*m,m,i))
        events.extend((l+(h-l)*a,i) for a,_,_,i in hull(
            (w+l*d,(h-l)*d,i) for w,d,i in lines))
    return events


@cache
def final(w):
    return ((ZERO,F(int(w==1)),F(int(w==0))),)


class Exact:
    def __init__(self,name):
        self.g=g=Game(name)
        self.row=[]
        for r in range(g.L):
            a,b=g.P.indptr[r:r+2]
            # All games in this test are deterministic with a uniform rival.
            # Verify the rational representation by counts.
            z=g.P.data[a:b]
            w=tuple(F(float(p)).limit_denominator(100) for p in z)
            assert sum(w)==1 and all(abs(float(x)-y)<1.e-14 for x,y in zip(w,z))
            self.row.append((w,tuple(map(int,g.P.indices[a:b]))))
        self.controls=[slice(a,b) for a,b in zip(g.offset,g.offset[1:])]
        self.f=[None]*g.n
        self.q=[None]*g.n
        for i in reversed(range(g.n)):
            self.q[i]=q=self.continue_from(i,self.f)
            self.f[i]=optimal(q)
        self.sites=list(map(int,g.nonempty))
        self.weights=self.uniform()
        self.average=combine(self.weights,[self.f[i] for i in self.sites])
        self.lookup={}

    def uniform(self):
        g=self.g
        sizes={s:int(sum(g.side[i]==s for i in self.sites)) for s in (-1,1)}
        return [F(1,2*sizes[g.side[i]]) for i in self.sites]

    def continue_from(self,i,curves):
        g=self.g
        def val(j):
            return curves[j] if j<g.n else final(g.side[i]*g.W[j-g.n])
        return [combine(w,[val(j) for j in ids]) for w,ids in self.row[self.controls[i]]]

    def verify(self):
        g=self.g
        for t in (ZERO,F(5,17),HALF,F(8,11),ONE):
            for side in (-1,1):
                reward=(g.W==side)+float(t)*(g.W==0)
                q=g.solve(side*reward[:,None])[0]
                ids=np.flatnonzero(g.side==side)
                expected=np.ravel(q[g.side[g.S]==side])
                actual=[float(price(v,t)) for i in ids for v in self.q[i]]
                assert np.max(np.abs(expected-actual))<1.e-12

    def fixed(self,t):
        if t not in self.lookup:
            v=[None]*self.g.n
            for i in reversed(range(self.g.n)):
                values=[price(p,t) for p in self.q[i]]
                v[i]=self.continue_from(i,v)[values.index(max(values))]
                assert len(v[i])==1 and price(v[i],t)==price(self.f[i],t)
            self.lookup[t]=v
        return self.lookup[t]

    def policies(self,grid,kind):
        v=[None]*self.g.n
        if kind=="splice":
            for i in reversed(range(self.g.n)):
                v[i]=choose(self.continue_from(i,v),splice(self.q[i],grid))
        else:
            for i in range(self.g.n):
                alt=[self.fixed(t)[i] for t in grid]
                steps=switches(weighted(self.f[i],grid),grid,kind=="joint")
                v[i]=choose(alt,steps)
        for i in self.sites:
            for t in grid:
                assert price(v[i],t)==price(self.f[i],t)
        return v

    def regret(self,grid,kind):
        curves=self.policies(grid,kind)
        loss=[diff(self.f[i],curves[i]) for i in self.sites]
        agg=combine(self.weights,[curves[i] for i in self.sites])
        avg=diff(self.average,agg)
        assert avg[1]==sum(w*t[1] for w,t in zip(self.weights,loss))
        return max(x for x,y in loss),max(y for x,y in loss),*avg,sum(x>0 for x,y in loss)
