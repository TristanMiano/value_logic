"""P7-C013: compare every one-bit daily task, without sampling.
Usage: python college.py DEST
"""
from collections import defaultdict
from math import comb
from pathlib import Path
import csv
import itertools
import sys
import numpy as np

V0=2.4/16**12
V1=2.4/256
HALF=(V1-V0)/2


def g(x):
    return ((x << 1) & 10) ^ (((x >> 1) & 5)*3)


def compare():
    # Complement so state 15 is accepted. Include both types of monotone
    # task modulo this symmetry.
    a,b = np.indices((16,16)).reshape(2,256)
    c = g(a)^g(b)^b
    subsets = np.arange(32768,65536,dtype=np.int64)
    bits = ((subsets[:,None] >> np.arange(16))&1).astype(np.int8)
    size = bits.sum(1)
    # Monotonicity on every edge
    monotone = np.ones(32768,dtype=bool)
    for i in (1,2,4,8):
        monotone &= (bits <= bits[:,np.arange(16)|i]).all(1)
    assert monotone.sum()==167
    N = (bits[:,a]*bits[:,b]*bits[:,c]).sum(1)
    result=defaultdict(list)
    for u,w,x,y in zip(subsets,size,N,monotone):
        # Classify after complementing to the smaller side.
        if w > 8:
            x = 256-48*w+3*w*w-x
            w = 16-w
        result[int(w),int(x)].append((int(u),bool(y)))
    return result


def laws(w,x):
    # Integer counts by number of accepted judgments in the triple,
    # for independent vs polynomial seasons, common denominator 4096.
    i = [comb(3,j)*(16-w)**(3-j)*w**j for j in range(4)]
    a = [n+(-1)**(3-j)*comb(3,j)*(16*x-w**3) for j,n in enumerate(i)]
    assert min(a)>=0 and sum(i)==sum(a)==4096
    return i,a


def experiments(n):
    for x in range(n+1):
        for y in range(n+1-x):
            for z in range(n+1-x-y):
                yield (x,y,z,n-x-y-z,comb(n,x)*comb(n-x,y)*comb(n-x-y,z))


def powers(p,n):
    return [[i**k for k in range(n+1)] for i in p]


def price(w,t,n,samples):
    i,a=laws(w,t)
    u,v,b,c=powers(i,n)
    r,s,h,k=powers(a,n)
    gain0=gain1=0
    for l,j,e,f,m in samples:
        if (B:=r[l]*s[j]*h[e]*k[f])>(A:=u[l]*v[j]*b[e]*c[f]):
            gain0+=m*A
            gain1+=m*B
    return gain0,gain1


def main(dest):
    dest.mkdir(exist_ok=True,parents=True)
    classes = compare()
    with (dest/'tasks.csv').open('w',newline='',encoding='utf8') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow('length w N tasks monotone example monotone_example false_buy buy accuracy value rank'.split())
        for n in (1,4,16,64):
            events=list(experiments(n))
            total=4096**n
            result=[]
            for (w,t),items in sorted(classes.items()):
                u,v=price(w,t,n,events)
                balance=v-u
                accuracy=(total+balance)/(2*total)
                mono=[j for j,inc in items if inc]
                line=[n,w,t,len(items),len(mono),hex(items[0][0]),hex(mono[0]) if mono else '']
                result.append((balance,line+[u/total,v/total,accuracy,(accuracy-.5)*HALF]))
            order=sorted(set(x for x,row in result),reverse=True)
            for balance,row in sorted(result,reverse=True):
                rank=order.index(balance)+1
                writer.writerow(row+[rank])
                if rank<=2 or row[1:3] in ([1,1],[4,16]):
                    print(*row,rank)

if __name__=='__main__':
    main(Path(sys.argv[1]))
