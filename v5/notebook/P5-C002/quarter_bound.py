"""Exact adversarial one-bit audit. P5-C002, Codex (GPT-6).
Run with no arguments using only the standard library. Pass the .npz from
quarters.py to compare inputs, optionally followed by a fresh export path.
"""
from fractions import Fraction as F
from pathlib import Path
from math import lcm
import json
import sys


def export(filename):
    import numpy as np
    d = np.load(filename)
    def panel(h, split):
        group = d[split]
        x = d["code"][group,h]
        hits = d["hits"][group,h]
        return [[int((x==i).sum())]+hits[x==i].sum(0).astype(int).tolist()
                for i in range(16)]
    return [{s:panel(h,s) for s in ("tr","cal","test")} for h in (0,1)]


def totals(rows):
    return [sum(v) for v in zip(*rows)]


def response(cal, test, partition, tasks):
    def quotes(rows):
        s = totals(rows)
        return [F(s[j], s[0]) for j in tasks]
    def value(p, row):
        return sum(row[j]*q-row[0]*q*q/2 for j,q in zip(tasks,p))/len(tasks)
    p = quotes(cal)
    q = [quotes([row for row, bit in zip(cal, partition) if bit==b]) for b in (0,1)]
    base = sum(value(q[0],r)-value(p,r) for r in test)
    scale = sum(r[0] for r in test)
    v = [(value(q[1],r)-value(q[0],r))/(2*scale) for r in test]
    den = lcm((base/scale).denominator, *(z.denominator for z in v))
    return int(base*den/scale), [int(z*den) for z in v], den


def row(g):
    return [((g >> i) & 1)*(1 if i==15 else 2) for i in range(16)]


def file_vectors(train):
    n, *success = totals(train)
    assert all(t[0]>0 for t in train)
    def vec(z):
        n0 = sum(r[0]*x for r,x in zip(train,z))
        s = [n*sum(r[j+1]*x for r,x in zip(train,z))-n0*success[j] for j in range(4)]
        return [n0]+s
    # Linear recursion to traverse all 2^16 corners.
    vertices = [[0]*5]
    for j in range(16):
        add = vec(row(1 << j))
        vertices += [[q+x for q,x in zip(v,add)] for v in vertices]
    assert vertices[-1]==vec(row(65535))
    def f(v):
        if v[0] == 0:
            return F(0)
        return F(sum(x*x for x in v[1:]), v[0]*(2*n-v[0]))
    opt = max(range(1<<16), key=lambda z:f(vertices[z]))
    return n, vertices, opt, f(vertices[opt])


def solve(tab, retained):
    n, vertices, opt, top = file_vectors(tab["tr"])
    assert opt < 32768
    assert opt in (32766,32767)
    part = [v//2 for v in row(opt)]
    target = top*retained
    a, b = target.numerator, target.denominator

    def good(v, scale=1):
        s = v[0]
        return (0<s<2*n*scale and
                b*sum(x*x for x in v[1:]) >= a*s*(2*n*scale-s))
    winners = {i for i,v in enumerate(vertices) if good(v)}
    def future(tasks):
        base, w, den = response(tab["cal"], tab["test"], part, tasks)
        def score(m):
            return base + sum(q*x for q,x in zip(w,row(m)))
        unit = 1 << 40
        lower = upper = score(opt)*unit
        witness = (opt,None,0)
        for i in sorted(winners):
            cash = score(i)
            if cash*unit < upper:
                lower = min(lower,cash*unit)
                upper = cash*unit
                witness = (i,None,0)
            for j in range(16):
                other = i^(1<<j)
                cost = w[j]*(1 if j==15 else 2)*(1-2*((i>>j)&1))
                if other in winners or cost>=0 or (cash+cost)*unit >= upper:
                    continue
                lo, hi = 0, unit
                v = vertices[i]
                diff = [x-y for x,y in zip(vertices[other],v)]
                while hi-lo>1:
                    z = (hi+lo)//2
                    if good([x*unit+y*z for x,y in zip(v,diff)],unit):
                        lo = z
                    else:
                        hi = z
                lower = min(lower, cash*unit+cost*hi)
                if cash*unit+cost*lo<upper:
                    upper = cash*unit+cost*lo
                    witness = (i,j,lo)
        assert 0<=upper-lower < den
        return F(score(opt),den),F(lower,den*unit),F(upper,den*unit),witness

    print("old peak, retained, good corners", float(top/(8*n*n)), float(retained), len(winners))
    for tasks in [range(1,5), range(5,11)]:
        actual, lower, upper, witness = future(tasks)
        print("nominal, worst [lower,upper] in billionths, attaining endpoint and edge",
              "%.9f"%actual,lower*10**9//1,-((-upper)*10**9//1), witness)


if __name__=="__main__":
    path = Path(__file__).with_name("quarter_cells.json")
    if len(sys.argv)==3:
        with Path(sys.argv[2]).open("x",encoding="ascii") as f:
            data = export(sys.argv[1])
            f.write("[\n"+",\n".join(json.dumps(row,sort_keys=True) for row in data)+"\n]\n")
    else:
        data = json.loads(path.read_text(encoding="ascii"))
        if len(sys.argv)==2:
            assert export(sys.argv[1])==data
            print("quarterly inputs agree")
    for tab in data:
        assert [totals(tab[k])[0] for k in ("tr","cal","test")] == [12000,4800,7200]
        for threshold in [F(99,100), F(9,10), F(3,4), F(1,2)]:
            solve(tab,threshold)
