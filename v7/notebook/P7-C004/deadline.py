"""Can a deadline-aware repair spare most of the safety margin?"""
import numpy as np
from numba import njit
from pathlib import Path
import sys
from exceptions import Book, closure, policy, check_upper, speed, trimmed, KINDS, TEACHERS
from summary import interval, table


@njit(cache=True)
def suggest(F,v,H,w,b,mate):
    n = len(F)
    urgency = np.zeros(n,np.float64)
    top = v.max()
    # Split one unit per late start over branches attaining its maximum.
    levels = np.full(top+1,-1,np.int32)
    link = np.zeros(n,np.int32)
    for i in range(n):
        d = v[i]
        link[i] = levels[d]
        levels[d] = i
        if d>H:
            urgency[i] += 1
    for d in range(top,2,-2):
        i = levels[d]
        while i>=0:
            z = F[i]
            r = 0
            for j in b[z]:
                if j<0:
                    break
                r += v[j]==d-2
            for j in b[z]:
                if j<0:
                    break
                if v[j]==d-2:
                    urgency[j] += urgency[i]/r
            i = link[i]
    time = np.full(len(b),top+2,np.int32)
    for z in range(len(b)):
        if b[z,0]<0:
            if mate[z]:
                time[z] = 1
            continue
        worst = 0
        for i in b[z]:
            if i<0:
                break
            if i==n:
                worst = top
                break
            worst = max(worst,v[i])
        time[z] = 2+worst
    priority = 0.
    agent,act = -1,-1
    for i in range(n):
        for z in w[i]:
            if z<0:
                break
            # Positive improvement anywhere is better than none.
            value = (v[i]-time[z])*(urgency[i]+1.e-9)
            if value>priority:
                priority = value
                agent,act = i,z
    return agent,act


def shorten(book,F,H=79):
    g = book.g
    h = F.copy()
    v = closure(h,g.black,g.mate)
    assert (v>0).all() and H>=g.parent.max()
    steps = 0
    while v.max()>H:
        i,z = suggest(h,v,H,g.white,g.black,g.mate)
        assert i>=0
        h[i] = z
        before = v
        v = closure(h,g.black,g.mate)
        assert (v>0).all() and (v<=before).all() and v[i]<before[i]
        steps += 1
    check_upper(h,g.white,g.black,g.mate,v,np.zeros(len(h),int))
    return h,v,steps


def test(work,kind,k,b):
    g = b.g
    z = np.load(work/'palace'/kind/f'{k}.npz')
    rows = []
    for fit,value in enumerate(z['original'][-1,0,:,TEACHERS.index('discount')]):
        F = policy(g.white,value)
        bad,cycles,_ = b.bounds(F)
        lower = bad+len(cycles)
        for approach in ('short','fan'):
            a,c,d = b.correct(F,approach,[9307,k,fit])
            sol,w = trimmed(b,F,a,c,'desc')
            fixed,t,count = shorten(b,sol)
            m = np.count_nonzero(F!=fixed)
            assert lower<=m
            rows.append(dict(ending=kind,player=fit,k=k,method=approach,n=b.n,lower=lower,
                             unbounded=np.sum(F!=sol),steps=count,edits=m,over=m-lower,top=t.max(),
                             average=t.mean(),complete=int(m==lower),rate=m/b.n))
    return rows


def report(work):
    rows = []
    for kind in KINDS:
        board = Book(work,kind)
        for k in range(50,82):
            rows += test(work,kind,k,board)
    table(work,'deadline',rows)


if __name__=='__main__':
    report(Path(sys.argv[1]))
