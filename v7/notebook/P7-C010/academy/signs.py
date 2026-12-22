"""Measure the contrast from sorting just on the shared sign. Standard library."""
from prove import *


def measure(folder):
    classes=load(folder)
    rows=[]
    for entry in read(folder/'lotteries.csv'):
        key=int(entry['key'])
        left,right=classes[key]
        dirs=[tuple(map(int,s.split(':'))) for s in entry['questions'].split()]
        x,y=[[answer(row,q) for q in dirs] for row in (left,right)]
        n=len(dirs)
        eq=[[F(1)]*(n+1),[z[0] for z in x]+[F(0)],[z[0] for z in y]+[F(0)]]
        if n==4:
            eq.append([a[1]-b[1] for a,b in zip(x,y)]+[F(0)])
        mass=weights(eq,n)
        price=[[z[2] for z in m] for m in (x,y)]
        need(all(x*y>0 for x,y in zip(*price)))
        need(left[-1]<0<right[-1])
        p=sum(w for w,z in zip(mass,price[0]) if z>0)
        need(0<p<1)
        small=min(p,1-p)
        lower=min(-left[-1],right[-1])+min(abs(z) for a in price for z in a)
        def benefit(b):
            pos=sum(w*z for w,z in zip(mass,b) if z>0)/p
            neg=sum(w*z for w,z in zip(mass,b) if z<0)/(1-p)
            return small*(pos-neg)
        gain=max(map(benefit,price))
        need(gain>=lower)
        rows.append((lower,gain,p))
    for name,col in zip(['bound','actual','P'],zip(*rows)):
        print(name,*[round(y,8) for y in [float(min(col)),sum(map(float,col))/len(col),float(max(col))]])


if __name__=='__main__':
    measure(Path(__file__).parent/'tables')
