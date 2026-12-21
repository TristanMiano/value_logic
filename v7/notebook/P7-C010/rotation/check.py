"""P7-C010. A cash-only buyer and the order of private lessons. Codex GPT-6."""
import csv
from fractions import Fraction as Q
from itertools import product
from math import cos, sin, sqrt, pi
from pathlib import Path
import sys

import numpy as np


X,Y,Z = np.eye(3)
I = np.eye(3)
A = .4
COST = .0004


def circle(m):
    c,s = .75,sqrt(7)/4
    def point(t):
        return [s*c*(cos(t)-1),s*sin(t),s*s*cos(t)+c*c]
    return np.array([Z]+[point(2*pi*i/m) for i in range(1,m)]+[Z])


def triangle(k):
    out = [Z]
    for a,b in [(Z,X),(X,Y),(Y,Z)]:
        for i in range(1,k):
            t = i*pi/(2*k)
            out.append(cos(t)*a+sin(t)*b)
        out.append(b)
    return np.array(out)


def run(points):
    # Unconditional projection, including the first Z. At zero error the
    # exact report costs nothing to skip. Keep covariance for all reports.
    matrix = I.copy()
    covariance = np.zeros((3,3))
    losses = []
    for n in points:
        np.testing.assert_allclose(n@n,1,atol=2e-14,rtol=0)
        losses.append((n@matrix[:,0]*A)**2/4)
        outer = np.outer(n,n)
        p = I-outer
        matrix = p@matrix
        covariance = p@covariance@p+outer
    np.testing.assert_allclose(covariance,I-matrix@matrix.T,atol=2e-11)
    return matrix, np.array(losses), covariance


def arcs():
    for k in [2,4,8,16,32,64]:
        a = triangle(k)
        c = cos(pi/(2*k))**k
        target = np.array([[0.,-c,0.],[c*c,0.,0.],[0.,0.,0.]])
        for forward in [True,False]:
            mat,losses,cov = run(a if forward else a[::-1])
            np.testing.assert_allclose(mat,target if forward else target.T,atol=1e-13)
            active = losses[losses>1e-20]
            assert len(active)==(2 if forward else 1)*k
            tiny = .003
            worst = sqrt(len(active))*tiny
            safe = (2*sqrt(min(active))-worst)**2/4-tiny**2/4
            if k<=8:
                assert worst**2/4 < COST < safe and 2*sqrt(min(active))>worst
            yield (k,'forward' if forward else 'reverse',len(active),
                   A*mat[1,0],min(active),sum(active),cov[1,1])


def smooth():
    for m in [8,16,32,64,128,256,512]:
        a = circle(m)
        f,l,v = run(a)
        r,s,w = run(a[::-1])
        np.testing.assert_allclose(l,s,atol=1.e-13)
        np.testing.assert_allclose(r,f.T,atol=1.e-13)
        np.testing.assert_allclose(f[1,0],-r[1,0],atol=1.e-13)
        bound = 2*pi*pi*A*(7/16)/m
        assert np.linalg.norm(A*f[:,0]-A*Y)<bound
        yield (m,A*f[0,0],A*f[1,0],A*r[1,0],bound,sum(l),v[1,1])


def regimes():
    # k=2. Use unnormalised integer directions at the arc midpoints.
    # The squared lengths 1 and 2 suffice for losses and projections.
    sequence = [(0,0,1),(1,0,1),(1,0,0),(1,1,0),
                (0,1,0),(0,1,1),(0,0,1)]
    for name,path in [('forward',sequence),('reverse',sequence[::-1])]:
        for bits in product((0,1),repeat=7):
            e = [Q(2,5),Q(0),Q(0)]
            spent = Q(0)
            for n,paid in zip(path,bits):
                size = sum(t*t for t in n)
                gap = sum(v*t for v,t in zip(e,n))
                if paid:
                    e = [v-t*gap/size for v,t in zip(e,n)]
                    spent += Q(1,2500)
                else:
                    spent += gap*gap/(4*size)
            yield name,''.join(map(str,bits)),spent,e[1]


def decisions():
    grid = sorted(set([Q(0),Q(1,20),Q(8,75),Q(4,25),Q(1,5),
                       Q(8,25),Q(1,2),Q(16,25),Q(1)]))
    history = list(regimes())
    g = Q(1,625)
    assert len(history)==256
    for timing in ('prepay','contingent'):
        for p in grid:
            ranking = {}
            for name,bits,c,v in history:
                fee = g if timing=='prepay' else p*g
                ranking[name,bits,False,v] = c+p*v*v/4
                ranking[name,bits,True,Q(0)] = c+fee
            best = min(ranking.values())
            if timing=='prepay':
                assert best == min(g+min(g,p/400),g/2+min(g,p/100))
            else:
                assert best == g/2+p*g
            for (name,bits,replay,v),cost in ranking.items():
                if best!=cost or (not p and replay):
                    continue
                assert bits==('0110011' if name=='forward' else '0001100')
                yield (timing,str(p),name,'L'+bits,int(replay),float(v),float(best))


def recurring():
    # Apply all scheduled corrections explicitly for eight consecutive laps.
    # The bound for every later lap is analytic, not inferred from this loop.
    e = A*X
    charge = error = 0.
    lower = A*np.exp(-pi*pi/8)
    assert lower>.11 and lower**2/4 > .0001/(1-.95)
    for j in range(8):
        k = 8*2**j
        theta = pi/(2*k)
        fee = .0001*sin(theta)**2
        active = 0
        for n in triangle(k):
            d = n@e
            if abs(d)<1e-13:
                continue
            active += 1
            assert d*d/4>fee/(1-.95)
            charge += fee
            error += d*d
            e = e-d*n
            assert np.linalg.norm(e)>lower
        assert active==(2 if j%2==0 else 1)*k
        expected = (Y,-X,-Y,X)[j%4]
        np.testing.assert_allclose(e/np.linalg.norm(e),expected,atol=2e-12)
        np.testing.assert_allclose(error+e@e,A*A,atol=1e-12)
    assert charge<.0001*pi*pi/8


def save(root,name,title,rows):
    with (root/name).open('w',newline='',encoding='utf-8') as out:
        w = csv.writer(out,lineterminator='\n')
        w.writerow(title.split())
        for row in rows:
            w.writerow([format(z,'.10g') if isinstance(z,(float,np.floating)) else z for z in row])


if __name__=='__main__':
    root = Path(sys.argv[1])
    root.mkdir(exist_ok=True,parents=True)
    recurring()
    save(root,'arcs.csv','k path nonzero service min_loss sum_loss noise_variance_ratio',arcs())
    save(root,'smooth.csv','m cash_error forward reverse bound sum_loss noise_variance_ratio',smooth())
    save(root,'choices.csv','timing chance path lessons replay service cost',decisions())
    print('Projection, variance, opposite paths and exact schedule checks passed.')
