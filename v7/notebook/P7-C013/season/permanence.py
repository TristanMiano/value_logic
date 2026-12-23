"""Independent counts for all common deterministic teachers at four uses.
Verify the all-length comparison and the price threshold, then compute the
increment from adapting only the last interview. python permanence.py DEST
"""
from collections import Counter
from fractions import Fraction as F
from math import isqrt
from college import compare, laws, experiments, price, g
from pathlib import Path
import sys
import csv


def breakpoints(classes):
    x=F(80,21)
    line=(4,16)
    dot=(1,1)
    assert F(9,8)**11 < x < 4 <= F(9,8)**12 < 6
    gain=lambda k,b:sum(max(v-u*b,0) for u,v in zip(*laws(*k)))
    knots={F(0),x,F(16)}
    for k in classes:
        i,a=laws(*k)
        knots.update(F(v,u) for u,v in zip(i,a) if u)
    # The upper envelope of the two rules is affine between consecutive
    # knots. Test both ends of each interval, and zero beyond the last.
    for b in sorted(knots):
        c=line if b<x else dot
        maximum=max(gain(k,b) for k in classes)
        assert gain(c,b)==maximum
        assert gain(line,b)==max(gain(k,b) for k in classes if k!=dot)
        if b==x: assert gain(line,b)==maximum
    assert max(knots)==16
    def ratio(k):
        i,a=laws(*k)
        s=sum(x for x,y in zip(i,a) if y)
        b=sum(F(x*x,y) for x,y in zip(i,a) if y)/s
        print(k,s,F(s,4096),b)
        assert max(F(x,y) for x,y in zip(i,a) if y)<=F(9,8)
        return F(s,4096),b
    s,u=ratio(line)
    t,v=ratio(dot)
    assert u<1 and v<1
    assert 1-u**11/4>s/t and F(3,4)>(s/t)**3


def independent(classes):
    # Generate possible triples, with no use of complement or moment formulas.
    sizes=Counter()
    outputs=[]
    for x in range(16):
        for y in range(16):
            z=g(x^y)^y
            outputs.append((x,y,z))
    for f in range(1<<16):
        if f.bit_count()>8 or (f.bit_count()==8 and f<32768): continue
        w=f.bit_count()
        count=sum((f>>x)&(f>>y)&(f>>z)&1 for x,y,z in outputs)
        sizes[w,count]+=1
    assert sizes=={k:len(v) for k,v in classes.items()}
    # Show the optimal form without assuming the time pattern.
    line,other=(4,16),set(classes)-{(4,16)}
    for n in range(1,7):
        records=list(experiments(n))
        def gain(k):
            a,b=price(*k,n,records)
            return b-a
        assert gain(line)>max(map(gain,other))
    for k in other:
        I,A=laws(*k)
        bh_lower=F(sum(isqrt(i*a*10**12) for i,a in zip(I,A)),4096*10**6)
        assert bh_lower**2>F(966,1000)
    assert (F(55,64)/F(966,1000))**6<F(1,2)
    assert (F(55,64)/F(966,1000))**7<F(1,2)


def switch(n):
    ia,aa=laws(4,16)
    ib,ab=laws(1,1)
    gain=frequency=0
    for *ns,m in experiments(n-1):
        u=v=1
        for i,a,t in zip(ia,aa,ns):
            u*=i**t
            v*=a**t
        a=sum(max(u*i,v*j) for i,j in zip(ia,aa))
        b=sum(max(u*i,v*j) for i,j in zip(ib,ab))
        if b>a:
            gain+=m*(b-a)
            frequency+=m*(u+v)
    return frequency/(2*4096**(n-1)),gain/(2*4096**n)


if __name__=='__main__':
    folder=Path(sys.argv[1])
    folder.mkdir(parents=True,exist_ok=True)
    classes=compare()
    independent(classes)
    breakpoints(classes)
    with (folder/'switch.csv').open('w',newline='',encoding='utf8') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(('terms','switch_frequency','accuracy_gain'))
        for n in (1,4,8,12,13,16,24,32,48,64):
            freq,gain=switch(n)
            assert (gain>0)==(n>=13)
            out.writerow((n,freq,gain))
