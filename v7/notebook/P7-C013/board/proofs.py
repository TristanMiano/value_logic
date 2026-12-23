"""Separate finite references for teaching orders, values, audits and intervals."""
import csv
import itertools as it
from pathlib import Path
import numpy as np
import scipy.stats as stats
import archive as A
import choice as C
import league as L
from literal import play
from field import cp
import other
import shallow
import teacher as T


def order_checks():
    """Read ranks and implications directly from the 15 case descriptions."""
    x=range(5)
    p=[set(s) for k in range(1,5) for s in it.combinations(x,k)]
    assert len(p)==30
    line=[({i},max) for i in x]
    line+=[({i,i+1},op) for i in range(4) for op in (max,min)]
    cases=line+[({0,4},max),({0,2,4},max)]
    w=[3,2,2,2,3]+[1]*8+[10,10]
    rays=list(it.permutations(x))
    assert tuple(rays)==A.ORDERS
    actual=[sum(1<<i for i,r in enumerate(p) if op(j in r for j in s))
            for s,op in cases]
    reports,unresolved=[],[]
    for order in rays:
        ranks=[1+(min if op==max else max)(map(order.index,s)) for s,op in cases]
        hist=[sum(w[j] for j,r in enumerate(ranks[:13]) if r==k) for k in range(1,6)]
        assert hist==[4]*5
        left=[]
        for j,k in enumerate(ranks):
            yes=sum(1<<i for i,z in enumerate(p) if z.issuperset(order[:k]))
            no=sum(1<<i for i,z in enumerate(p) if z.issubset(order[:k-1]))
            assert not (yes & ~actual[j] or no & actual[j])
            left.append(((1<<30)-1)^(yes|no))
        assert sum((30-r.bit_count())*z for r,z in zip(left[:13],w))==208
        reports.append(ranks)
        unresolved.append(left)
    pairs=list(it.combinations(range(len(rays)),2))
    assert pairs==list(map(tuple,C.PAIRS))
    top,plain,inside=[],[],[]
    for a,b in pairs:
        unknown=[(i&j).bit_count() for i,j in zip(unresolved[a],unresolved[b])]
        weighted=[k*z for k,z in zip(unknown,w)]
        top.append(sum(weighted[:13]))
        plain.append(sum(weighted))
        # Use the game restriction. A query needs checking if two cases
        # in the same cell can give different answers.
        bounds={}
        codes=list(zip(reports[a],reports[b]))
        for v,u in zip(codes,actual):
            lo,hi=bounds.get(v,(u,u))
            bounds[v]=(lo&u,hi|u)
        inside.append(sum(z*(bounds[v][0]^bounds[v][1]).bit_count() for v,z in zip(codes,w)))
    top=np.array(top)
    plain=np.array(plain)
    inside=np.array(inside)
    assert np.allclose(top/600,C.profile(*C.line())[0].mean(1))
    assert sorted(top)[:2]==[184,186]
    assert np.array_equal(np.flatnonzero(top==184),[C.AIM])
    for s,incumbent in zip([324,328,330],[1,2,2]):
        assert sum(plain==s)==incumbent
    assert np.all(inside[plain<330]==80) and sum(plain<330)==3
    assert np.all(inside[plain==330]==0) and sum(inside==0)>2
    assert plain[C.AIM]==324
    for index in np.where(plain==330)[0]:
        a,b=pairs[index]
        assert rays[b]==rays[a][::-1]
        assert rays[a] in ((0,4,1,3,2),(2,1,3,0,4))
    assert np.all(40*plain+3*inside>=40*330)
    assert (40*plain+3*inside==40*330).sum()==3
    print('Balanced grades, isolated optimum, exact 3/43 switch over all 7,140 pairs OK')


def process(b,p,budget=None,past=False,ours=0,theirs=0,agency=0):
    if budget==0:
        m=int(b.sum())
        g=[m<=-len(b), -len(b)<m<0,m==0,0<m<len(b),m>=len(b)].index(True)
        return np.array([(t>>g)&1 for t in range(32)])
    after=list(play(b,p))
    rem=None if budget is None else budget-1
    if after:
        scores=[]
        for loc,r in after:
            got=int((b==-p).sum()-(r==-p).sum())
            val=process(r,-p,rem,False,ours+got*(p==1),theirs+got*(p==-1),agency+p)
            scores.append(val)
        return (np.max if p==1 else np.min)(scores,axis=0)
    if not past or rem is not None:
        return process(b,-p,rem,True,ours,theirs,agency)
    mid=int(b[1:-1,1:-1].sum())
    m=int(b.sum())
    return np.array([m,-m,-abs(m),abs(m),int(0<m<=len(b)),-abs(m-len(b)),
                     m-mid,mid,ours,-ours,theirs,-theirs,ours+theirs,-ours-theirs,
                     agency,-agency])


def board_checks():
    from switch import RANKS,CERT,public
    for n in (8,26):
        src,loc,word,x,mass=L.generate(n,12,5,70000+n,1)
        one,two,_=shallow.short(src,loc)
        more=other.extras(src,loc)
        for j,b in enumerate(src):
            openings=dict(play(b,1))
            for i,a in enumerate(loc[j]):
                if a<0:
                    continue
                after=openings[divmod(int(a),n)]
                count=int((b==-1).sum()-(after==-1).sum())
                assert np.array_equal(more[j,i],process(after,-1,ours=count,agency=1))
                for limit,data in enumerate((one,two),1):
                    assert np.array_equal(A.read(data[j,i]),process(after,-1,budget=limit))
        exact=C.menus(word)
        for pos in [C.AIM,*range(0,7140,131)]:
            q=A.covered([A.ORDERS[j] for j in C.PAIRS[pos]])
            assert abs(A.risk(word,q,C.SINGLE)[0].mean()-exact[pos])<1e-10
        legal=word[word!=0]
        cells=public(legal)
        for j,orders in enumerate(RANKS):
            y,z=A.implications(legal,A.queries(orders))
            answers=CERT[j,cells[:,j]]
            assert np.array_equal(answers==1,A.read(y,C.SINGLE))
            assert np.array_equal(answers==0,A.read(z,C.SINGLE))
    print('Alternative minimax, short search, menu exposure and all paid grade decoders OK')


def risk_checks():
    import math
    # Jeffreys (.5,.5), one observation, potential majority switch.
    moment=lambda j: math.prod((.5+k)/(2+k) for k in range(j))
    assert moment(1)==.25 and 2*moment(3)-moment(2)==1/32
    for p in np.linspace(0,1,101):
        diff=p*(1-p)*(1-2*p)**2
        expected=0.
        for a,b,c,y in it.product(range(2),repeat=4):
            v=a+b+c+y
            expected+=p**v*(1-p)**(4-v)*(int(a!=y)-int((a+b+c>=2)!=y))
        assert abs(diff-expected)<1e-10
        for y in (0,1):
            e=min(p,1-p)
            assert abs((p-y)**2-(e*e+(1-2*e)*((p>.5)!=y)))<1e-10
    # Validate U-centering independently using full Gram matrices.
    rng=np.random.default_rng(5711)
    def u(x):
        n=len(x)
        v=x@x.T
        np.fill_diagonal(v,0)
        c=v.sum(0)/(n-2)
        v+=c.sum()/(n-1)-c[:,None]-c[None,:]
        np.fill_diagonal(v,0)
        assert abs(v.sum(1)).max()<1e-9
        return v/np.linalg.norm(v)
    x,y=rng.normal(size=(37,8)),rng.normal(size=(37,15))
    assert np.isclose(T.geometry(x,y),(u(x)*u(y)).sum())
    print('Two-check threshold, uniform fee identity and U-centering OK')


def intervals(base):
    for path in ('stability.csv','pool_stability.csv'):
        if not (base/path).is_file():
            raise FileNotFoundError(path)
        rows=list(csv.DictReader((base/path).open()))
        assert len(rows)==(40 if path.startswith('pool') else 120)
        tail=.025/(3*len(rows))
        for row in rows:
            for k in ('shape','stakes','returns'):
                count=int(row[k])
                si=stats.binomtest(count,64).proportion_ci(1-2*tail)
                assert np.allclose(si,cp(count,64,tail),atol=1e-10,rtol=0)
                assert [round(a,6) for a in si]==[float(row[k+s]) for s in ('_lo','_hi')]
    for name in ('archive_checks.csv','uses_checks.csv'):
        rows=list(csv.DictReader((base/name).open()))
        for r in rows:
            if int(r['exact']):
                si=stats.binomtest(round(64*float(r['value'])),64).proportion_ci(1-.05/len(rows))
                assert np.allclose(si,[float(r['low']),float(r['high'])],atol=1e-10,rtol=0)
    print('All exact binary interval endpoints agree with binomial inversion')


if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument('--tables',type=Path,default=Path(__file__).parent/'tables')
    args=p.parse_args()
    A.checks()
    order_checks()
    board_checks()
    risk_checks()
    intervals(args.tables)
