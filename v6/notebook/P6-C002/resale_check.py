"""Independent integration of a buyer's profit and the disclosure bounds."""
from resale_test import (np,CAP,premiums,exposures,train,TS,price,enter,pair,
                         TABLES,torch)
from scipy.integrate import quad
from math import erf,exp,sqrt,pi


def premium(q,t):
    return sum(max(x,t) for x in q)/2-max(sum(q)/2,t)


def sale(w,b):
    # Directly integrate the fee rather than computing the fraction bought.
    h=max(0.,min(b,CAP))
    return (w*h-h*h/2)/CAP


def check_integral(rng):
    worst=0.
    for _ in range(100):
        w0,w1=rng.uniform(0,.25,2)
        b=rng.uniform(0,.25)
        d=rng.uniform(0,6)
        s=rng.uniform(.001,.06)
        # Standardize the means to -d/2 and d/2. In tails discarded beyond
        # 12 the distance from each mean is at least nine standard deviations.
        pdf=lambda y:exp(-.5*y*y)/sqrt(2*pi)
        def contract(y):
            a,c=pdf(y+d/2),pdf(y-d/2)
            w=(a*w0+c*w1)/(a+c)
            return .5*(a+c)*sale(w,w)
        v=quad(contract,-12,12,epsabs=1.e-10,points=[0],limit=300)[0]
        ideal=(sale(w0,w0)+sale(w1,w1))/2
        base=sale((w0+w1)/2,(w0+w1)/2)
        upper=base+(ideal-base)*erf(d/(2*sqrt(2)))
        late=quad(lambda y:pdf(y)*sale(w0,b+y*s),-12,12,
                    points=[x for x in [-b/s,(CAP-b)/s,0] if -12<x<12])[0]
        lower=sale(w0,w0)-((b-w0)**2+s*s)/(2*CAP)
        worst=max(worst,v-upper,base-v,lower-late)
    assert worst<1.e-7
    return worst


def check_posterior(rng):
    for _ in range(1000):
        a=rng.dirichlet(np.ones(5))
        b=rng.dirichlet(np.ones(5))
        d=np.sum(abs(a-b))/2
        z=a/(a+b)
        m=(a+b)/2
        x,y=rng.uniform(0,.25,2)
        def f(u):
            w=u*x+(1-u)*y
            return sale(w,w)
        value=sum(p*f(u) for p,u in zip(m,z))
        k=m[z<=.5].sum()
        below=k*f(.5-d/(4*k))+(1-k)*f(.5+d/(4*(1-k)))
        high=(1-d)*f(.5)+d*(f(0)+f(1))/2
        assert below-1.e-11<=value<=high+1.e-11


@torch.no_grad()
def check_sales(m,seed,n):
    r=premiums(m,seed,n)
    xs,ys,cs,ds,_,_,_,_=exposures(np.random.default_rng(seed+9827),n)
    g=np.zeros(5)
    gaps=[]
    for i in range(n):
        x,y,c,d=xs[i],ys[i],cs[i],ds[i]
        assert x[0]>x[1] and c[0]>c[1]
        first=[]
        for a,b in ((x,y),(x[::-1],y[::-1])):
            h=pair(m,enter(m,a[None,:]),enter(m,b[None,:]),TABLES['AND'][None,:])
            first.append((h,a*b))
        v0,v1=(price(m,u)[0] for u,_ in first)
        D=sqrt(sum(float(a-b)**2 for a,b in zip(v0,v1)))
        gaps.append(D)
        for second in (c*d,(c*d)[::-1]):
            z=enter(m,second[None,:])
            bids=[price(m,pair(m,h,z,TABLES['AND'][None,:]))[0] for h,_ in first]
            for j,t in enumerate(TS):
                a,b=(premium(second*q,t) for h,q in first)
                for k,w in enumerate([a,b]):
                    blind=sale(w,(a+b)/2)
                    ideal=sale(w,w)
                    bid=bids[k][j]
                    g+=[ideal,blind,sale(w,bid),
                        blind+erf(D/(.02*sqrt(2)))*(ideal-blind),
                        ideal-((w-bid)**2+.01**2)/(2*CAP)]
    f=g/(4*n*len(TS))
    y=np.array([r[k] for k in ['best','blind','book_mixed','main_upper','main_lower']])
    # Evaluation as separate individual calls can change float32 arithmetic.
    gap=max(abs(f-y))
    assert gap<2.e-5 and abs(r['panel_gap']-np.mean(gaps))<1.e-5
    return gap


if __name__=='__main__':
    rng=np.random.default_rng(7185)
    check_posterior(rng)
    print('1000 finite posteriors and 100 Gaussian tests',check_integral(rng))
    m=train(7422,'wide',steps=1100)
    print('independent settlement 1360 bids, largest difference',check_sales(m,7492,20))
