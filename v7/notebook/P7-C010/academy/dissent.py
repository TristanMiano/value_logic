"""Exact probability of opposite signs needed to recover independent service."""
from prove import *
from itertools import accumulate


def frontier(x,y,w):
    # Fractions, with quantiles on [0,1].
    ex,ey=[sum(u*z for u,z in zip(w,bids)) for bids in [x,y]]
    n=sum(u for u,z in zip(w,x) if z<0)
    need(ex<0<ey and all(a*b>0 for a,b in zip(x,y)))
    c=min(map(abs,x+y))
    excess=sum(u*a*b for u,a,b in zip(w,x,y))-ex*ey
    need(excess>=(c-ex)*(c+ey))
    edges=[]
    for a in [x,y]:
        pairs=sorted(zip(a,w))
        ends=list(accumulate([b for _,b in pairs]))
        edges.append(list(zip([F(0)]+ends,ends,[v for v,_ in pairs])))
    def low(r):
        # Four disjoint blocks; reverse rank in each.
        total=F(0)
        for lo,hi,s in [(0,r,1),(r,n,n+r),(n,1-r,n+1-r),(1-r,1,1)]:
            for a,b,i in edges[0]:
                if b<=lo or a>=hi:
                    continue
                for d,e,j in edges[1]:
                    m=min(hi,b,s-d)-max(lo,a,s-e)
                    if m>0:
                        total+=m*i*j
        return total-ex*ey
    # On each linear segment endpoints lie at a marginal cutoff or
    # a moving reversal sum equal to two cutoffs added together.
    l,h=F(0),n*(1-n)
    breaks={l,h}
    for _,b,_ in edges[0]:
        for _,e,_ in edges[1]:
            for z in (b,e,1-b,1-e,b+e-n,n+1-b-e):
                if l<z<h:
                    breaks.add(z)
    cuts=sorted(breaks)
    i,j=0,len(cuts)-1
    while j-i>1:
        k=(i+j)//2
        if low(cuts[k])>0:
            i=k
        else:
            j=k
    l,h=cuts[i],cuts[j]
    a,b=low(l),low(h)
    need(a>0>=b)
    r=l+a*(h-l)/(a-b)
    need(low(r)==0 and (c-ex)*(c+ey)/(1+c)**2<=2*r<=2*n*(1-n))
    return c,excess/4,2*r,2*n*(1-n)


def run(folder):
    bank=load(folder)
    out=[]
    for row in read(folder/'lotteries.csv'):
        k=int(row['key'])
        dirs=[tuple(map(int,s.split(':'))) for s in row['questions'].split()]
        x,y=[[answer(u,t) for t in dirs] for u in bank[k]]
        n=len(dirs)
        rem=[[F(1)]*(n+1),[a[0] for a in x]+[F(0)],[a[0] for a in y]+[F(0)]]
        if n==4:
            rem.append([a[1]-b[1] for a,b in zip(x,y)]+[F(0)])
        w=weights(rem,n)
        need(min(w)>0 and sum(w)==1)
        out.append(frontier([a[2] for a in x],[a[2] for a in y],w))
    need(len(out)==768)
    for label,z in zip(['charge','joint','least','independent'],zip(*out)):
        print(label, 'min / mean / max',float(min(z)),sum(map(float,z))/len(z),float(max(z)))
    print('at least .40',sum(q[2]>=F(2,5) for q in out))
    print('max saving',max(float(q[3]-q[2]) for q in out))


if __name__=='__main__':
    run(Path(__file__).resolve().parent/'tables')
