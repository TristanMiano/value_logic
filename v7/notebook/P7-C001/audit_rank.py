"""Rational checks of alternative price laws, partial identification and welfare protection."""
from itertools import combinations_with_replacement,product
from fractions import Fraction as F
from math import comb


def ranks():
    # Integrate cost directly over today's quote u in the dispute band.
    # With j successful labels, at most j-1 stored prices may be smaller.
    # E[u^d 1{rank<=j}] for U uniform. No order-statistic formula for the saving presumed.
    for k in range(1,13):
        prob=list(range(k+1))
        for power in (0,1,2,3,6):
            moments=[sum(F(comb(k-1,r))*
                     F(1,comb(k-1+power,r+power)*(k+power)) for r in range(j)) for j in prob]
            for p in (F(1,16),F(1,4),F(1,2),F(3,4),F(15,16)):
                expected=sum(comb(k,j)*p**j*(1-p)**(k-j)*moments[j] for j in prob)
                gain=p/(power+1)-expected
                assert gain>=0
                if power==0 or k==1:assert gain==0
                if power==1:assert gain==p*(1-p)*F(k-1,2*(k+1))
                yield k,power,p,gain


def certificate():
    # Binary decisions simulated at the actual money prices, including ties.
    M=F(3,20)
    B=F(401,100)
    count=0
    for l,h in combinations_with_replacement([F(i,32) for i in range(33)],2):
        if h-l==1:continue
        p=l/(1-h+l)
        lo=[F(0),F(0)]
        hi=[F(1),F(1)]
        for k in range(8):
            for i,price in enumerate((l,h)):
                guess=(lo[i]+hi[i])/2
                if price<=guess:hi[i]=guess
                else:lo[i]=guess
            a,b=lo
            c,d=hi
            L=a/(1-b+a)
            U=c/(1-d+c)
            q=(L+U)/2
            floor=M*min(L*(1-L),U*(1-U))*max(0,b-c)**2/2-(U-L)*(B+M)/2
            for v in (-B,B):
                def integral(x):return v*x-M*x*x/2
                benefit=integral(q)-(1-p)*integral(l)-p*integral(h)
                assert benefit>=floor
                count+=1
    return count


def check():
    rank=list(ranks())
    print("Exact rank checks",len(rank),"welfare checks",certificate())
    # Why the one-third multiplier is not distribution-free.
    for i in (1,2,3):
        result=next(g for k,d,p,g in rank if k==2 and p==F(1,2) and d==i)
        optimum=(F(1,2)-F(1,2)**(i+1))/(i+1)
        print(i,result,optimum,result/optimum)


if __name__=="__main__":check()
