"""Independent and pooled one-bit sale. No training data. Deterministic quadrature."""
import numpy as np
from scipy.integrate import quad
from scipy.special import ndtri, owens_t, roots_legendre
from scipy.stats import binom
from promote import at_fee

Q=np.array([.9,.9*(1-3*np.arccos(.75)/np.pi)])
R=np.array([.5,1.])
P=(1-Q[1])/3
N=4096
VALUE=4000


def explain(a,b):
    # Information ratio Var(E[sign|report]). Compute CDF and SF separately for stability.
    lo=a+b
    hi=2-lo
    return np.divide((a-b)**2,lo*hi,out=np.zeros_like(lo),where=(lo>1e-10)&(hi>1e-10))


def bestcut(rates,n=N):
    k=np.arange(n)
    left=binom.cdf(k[:,None],n,rates)
    right=binom.sf(k[:,None],n,rates)
    rare=np.where(left.sum(axis=1,keepdims=True)<=1,left,right)
    num=(rare[:,0]-rare[:,1])**2
    denom=left.sum(axis=1)*right.sum(axis=1)
    gain=np.divide(num,denom,out=np.zeros_like(num),where=denom>1e-210)
    assert gain.min()>=0 and gain.max()<=1+1e-10
    i=int(gain.argmax())
    assert abs(gain[i]-explain(*right[i]))<1e-10
    assert abs(1-left[i].mean()-right[i].mean())<1e-12
    # Ordered alternatives, optimize classification separately from squared loss.
    s=int(np.argmin(right[:,0]+left[:,1]))
    return gain[i],i,right[i],.5*(right[s,0]+left[s,1]),s


def swap(bands,order):
    # Swap the two halves of each of 'bands' equal intervals.
    z,w=roots_legendre(order)
    r0,rw=roots_legendre(48)
    r=(r0+1)/4
    u=(np.arange(bands)[:,None]+(z+1)/4)/bands
    v=u+.5/bands
    x=ndtri(u)[:,:,None]
    y=ndtri(v)[:,:,None]
    # Joint CDF via integral of bivariate density in correlation from 0 to .5.
    inc=np.exp(-(x*x-2*r*x*y+y*y)/(2-2*r*r))@(rw/(8*np.pi*np.sqrt(1-r*r)))
    sep=u+v-2*u*v
    first=((sep-Q[0]*2*inc)@w).mean()/2
    second=(1-Q[1])*(sep@w).mean()/2+Q[1]*.5/bands
    return np.array([first,second])


def logs(order):
    # Entire fee + both decisions, upper bound via Hellinger affinity.
    z,w=roots_legendre(order)
    u=(z+1)/2
    # For equal cuts, one off-diagonal probability in the Gaussian component
    # is twice Owen's T. With identical signals it is zero.
    x=(1-Q[0])*u*(1-u)+Q[0]*2*owens_t(ndtri(u),np.sqrt(1/3))
    y=(1-Q[1])*u*(1-u)
    p=np.stack([u-x,1-u-x,x,x])
    q=np.stack([u-y,1-u-y,y,y])
    assert abs((x@w)-P)<1e-8 and abs((y@w)-P)<1e-8
    bc=np.sqrt(p*q).sum(axis=0)@w/2
    return bc,1-bc**(2*N)


def report(title,rates,sales=True):
    I,cut,tail,err,zero=bestcut(rates)
    expense=N*(np.mean(rates)-P) if sales else 0.
    net=VALUE*I-expense
    print(title,"rates",rates,"power",round(I,8),">",cut,"min err",round(err,6),
          "cost",round(expense,3),"net",round(net,3))
    if title=="swap3":
        posterior=np.array([(1-tail[1])/(2-tail.sum()),tail[1]/tail.sum()])
        q=.5+.5*posterior
        p=.5*np.array([2-tail.sum(),tail.sum()])
        assert abs(I-(p@(q-.75)**2)/.25**2)<1e-10
        print("posterior forecasts",q,"min classification threshold",zero)
    return net


if __name__=="__main__":
    print("q",Q,"baseline",P)
    ind=.5-Q*np.arcsin(R/2)/np.pi
    reflected=1-((1-Q)/3+Q*np.arccos((1-R)/2)/np.pi)
    report("independent",ind)
    report("reflected",reflected)
    report("rival ledger",reflected,False)
    flag0=quad(lambda u:2*u*(1-u),.25,.75)[0]
    marked=(1-Q)*flag0
    marked[0]+=Q[0]*quad(lambda u:4*owens_t(ndtri(u),np.sqrt(1/3)),.25,.75)[0]
    report("marked charge only",marked,False)
    for b in (1,2,3,4,5,6,8,10,12,15,20,40,80):
        rates=swap(b,512)
        assert np.max(np.abs(swap(b,256)-rates))<2e-8
        net=report("swap"+str(b),rates)
        if b==3:
            proposal=net
            other=sum(quad(lambda u:at_fee(u,u+1/(2*b),.5,Q[0]),
                           i/b,(i+.5)/b,epsabs=1e-11)[0]*2 for i in range(b))
            assert abs(other-rates[0])<2e-9
            print("independent integration",other)
    print("exact log upper",logs(256),logs(512))
    print("direct")
    k=np.arange(101)
    power=(1-2.**(-k))/(1+2.**(-k))
    count=k/2+(1-2.**(-k))
    for c in (10,100,200,300,500):
        gains=VALUE*power-c*count
        print(c,gains.argmax(),gains.max())
        assert c*count[-1]>VALUE*(1-power[-2])+c*count[-2]
    costs=(VALUE*power[1:]-proposal)/count[1:]
    print("direct breakeven",costs.argmax()+1,costs.max())
    assert VALUE/count[-1]<costs.max()
