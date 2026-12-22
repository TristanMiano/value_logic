"""Verify continuous impossibility and constructive pair lotteries. Standard library only.

Numbers in the feature table are binary64 parameters, taken as exact rationals
after parsing. Verify all assertions with integer or rational arithmetic. No
optimization, grid, floating tolerance, or generation of neural data is needed.
"""
from fractions import Fraction as F
from pathlib import Path
from math import comb,factorial,lcm
import csv
import sys


def need(condition):
    if not condition:
        raise ValueError('invalid certificate')


def read(file):
    with file.open(encoding='utf8') as src:
        return list(csv.DictReader(src))


def load(folder):
    rows=read(folder/'precise.csv')
    need(len(rows)==1536)
    data={}
    for i,row in enumerate(rows):
        k=int(row['key'])
        need(k==88500+i//2 and int(row['side'])==i%2)
        args=tuple(F(float.fromhex(row[name])) for name in ['xx','xy','yy','x','y'])
        a,b,c,x,y=args
        need(a>0 and a*c>b*b and -1<x<1 and -1<y<1)
        data.setdefault(k,[]).append(args)
    return data


def mul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out


def plus(a,b):
    need(len(a)==len(b))
    return [x+y for x,y in zip(a,b)]


def scale(x,b):
    return [x*v for v in b]


def positive(b,limit=30):
    """Bernstein coefficients, common positive scaling. Bisect until signed."""
    if min(b)>0:
        return 0
    need(limit>0 and b[0]>0 and b[-1]>0)
    n=len(b)-1
    lo,hi=[],[]
    while b:
        lo.append(b[0]<<(len(b)-1))
        hi.append(b[-1]<<(len(b)-1))
        b=[x+y for x,y in zip(b,b[1:])]
    need(len(lo)==n+1)
    return 1+max(positive(lo,limit-1),positive(hi[::-1],limit-1))


def line(poly):
    n=len(poly)-1
    need(n%2==0)
    depth=0
    for p in [poly,poly[::-1]]:
        for sign in (1,-1):
            a=[v*sign**i*factorial(i)*factorial(n-i) for i,v in enumerate(p)]
            b=[sum(a[j]*comb(k,j) for j in range(k+1)) for k in range(n+1)]
            depth=max(depth,positive(b))
    return depth


def separation(rows,coef,student,mu):
    """Strictly positive for every non-blank signed direction, including vertical."""
    S=lcm(*(v.denominator for row in rows for v in row),2)
    need(len(rows)==len(coef) and mu>=0 and (mu==0 or 0<=student<len(rows)))
    n,d=[0],[1]
    for i,(row,lam) in enumerate(zip(rows,coef)):
        A,B,C,x,h=[int(v*S) for v in row]
        a=x-S//2
        den=[A,2*B,C]
        inc=mul([-B,-C],[a,h])
        post=plus(scale(h,den),inc)
        # Service price stays strictly within the fee interval for every t.
        for sign in [1,-1]:
            k,l,m=plus(scale(S,den),scale(sign,post))
            need(k>0 and 4*k*m>l*l)
        n=plus(mul(n,den),scale(lam,mul(d,inc)))
        d=mul(d,den)
        if i==student:
            square=mul(den,den)
            cap=plus(scale(3*a*a+7*h*h,square),scale(-7,mul(post,post)))
    if mu:
        # Even granting complete elimination of the future cash error,
        # the student's monetary gain is at most cap/(40 S^2 square).
        n=plus(scale(40*S,mul(n,square)),scale(-mu,mul(d,cap)))
    return line(n)


def answer(row,direction):
    A,B,C,x,h=row
    a=x-F(1,2)
    q,r=direction
    denom=A*q*q+2*B*q*r+C*r*r
    need(denom>0)
    jump=(a*q+h*r)/denom
    y=h-(B*q+C*r)*jump
    new=x-(A*q+B*r)*jump
    need(-1<y<1)
    change=y-h
    cash_error=min(F(1),max(F(-1),new))-F(1,2)
    cash=(3*(a*a-cash_error**2)+7*(h*h-y*y))/40
    return change,cash,y


def weights(system,n):
    """Rational elimination. The last column holds the right hand side."""
    for i in range(n):
        j=next(j for j in range(i,len(system)) if system[j][i])
        system[i],system[j]=system[j],system[i]
        p=system[i][i]
        system[i]=[x/p for x in system[i]]
        for j,row in enumerate(system):
            if j!=i:
                system[j]=[x-row[i]*y for x,y in zip(row,system[i])]
    return [row[-1] for row in system[:n]]


def achievable(pair,dirs):
    n=len(dirs)
    need(2<=n<=4)
    z=[[answer(row,q) for q in dirs] for row in pair]
    a,b=[[v[0] for v in row] for row in z]
    dl=[x[1]-y[1] for x,y in zip(*z)]
    system=[[F(1)]*(n+1),a+[F(0)],b+[F(0)]]
    if n==4:
        system.append(dl+[F(0)])
    mix=weights(system,n)
    need(sum(mix)==1 and min(mix)>0)
    gain=[]
    for row in z:
        need(sum(w*y[0] for w,y in zip(mix,row))==0)
        value=sum(w*y[1] for w,y in zip(mix,row))
        need(value>F(1,2500))
        gain.append(value)
    same=all(x[2]*y[2]>0 for x,y in zip(*z))
    return min(gain),same


def exception(data):
    room=sum((data[88584+j] for j in range(4)),[])
    dirs=[(100,0),(97,24),(88,47),(80,60),(60,80),(24,97),(-24,97),(-63,77),(-71,71)]
    results=[[answer(row,q) for q in dirs] for row in room]
    lines=[[F(1)]*10]+[[a[0] for a in personal]+[F(0)] for personal in results]
    mix=weights(lines,9)
    need(min(mix)>0 and sum(mix)==1)
    for line in results:
        need(sum(w*r[0] for w,r in zip(mix,line))==0)
        need(sum(w*r[1] for w,r in zip(mix,line))<0)


def verify(folder):
    data=load(folder)
    cert=read(folder/'separate.csv')
    need(len(cert)==192)
    depth=0
    moments=0
    for i,row in enumerate(cert):
        k=int(row['key'])
        need(k==88500+4*i)
        room=sum((data[k+j] for j in range(4)),[])
        lam=[int(row['w'+str(j)]) for j in range(8)]
        mu=int(row['mu'])
        moments+=int(mu==0)
        depth=max(depth,separation(room,lam,int(row['student']),mu))
    plans=read(folder/'lotteries.csv')
    need(len(plans)==768)
    same=0
    weak=0
    smallest=F(1)
    for i,row in enumerate(plans):
        k=int(row['key'])
        need(k==88500+i)
        directions=[tuple(map(int,s.split(':'))) for s in row['questions'].split()]
        price,sgn=achievable(data[k],directions)
        same+=int(sgn)
        smallest=min(price,smallest)
        need(any(answer(row,q)[1]<F(1,2500) for row in data[k] for q in directions))
        weak+=int(all(abs(answer(row,q)[2])>F(1,25) for row in data[k] for q in directions))
    need(same==768 and moments==191 and smallest>F(3414,1000000))
    exception(data)
    print('verified the ninth-direction example at 88584, and',weak,'material pair plans')
    print('verified',len(cert),'classrooms,',moments,'by frequencies alone, depth',depth)
    print('verified',len(plans),'pair lotteries,',same,'same sign throughout, min gain >',
          (smallest.numerator*10**8//smallest.denominator)/10**8-1.e-8)


if __name__=='__main__':
    verify(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent/'tables')
