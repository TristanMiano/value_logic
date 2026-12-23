"""Finite theory for the ring game. Codex (GPT-6), P7-C013. No draws."""
from itertools import product
import numpy as np

def hand(signs):
    """First column specifies payoff for the difference of two hands."""
    g=np.r_[0.,signs,-np.asarray(signs)[::-1]]
    i=np.arange(len(g))
    return g[(i[:,None]-i)%len(i)]

def games(n=11):
    return np.asarray([hand(s) for s in product((1,-1), repeat=(n-1)//2)])

def level(n=11):
    t=games(n)
    error=t.transpose(0,2,1)@t-(n*np.eye(n)-1)
    return t[np.argmin((error**2).sum(axis=(1,2)))]

def reader(t,noise=.15,m=128,a=1.):
    n=len(t)
    c=1/(n*(n*a+1))
    # Row arrays. x P = x. Y = (x + e) T^t + eta.
    return np.linalg.pinv((1+n*a/m)*(t@t.T)+noise**2/c*np.eye(n))@t

def recovery(t,noise=.15,m=128,a=1.):
    h=t.T@reader(t,noise,m,a)
    return h, np.linalg.eigvalsh(h)[1:]

def label(t):
    return ' '.join(map(str,np.flatnonzero(t[:,0]>0)))

if __name__=='__main__':
    for n in [7,9,11,13,15,19]:
        ts=games(n)
        best=level(n)
        g=ts[0]
        print(n, label(best), np.linalg.norm(best.T@best-(n*np.eye(n)-1)))
        if n==11:
            for t in [g,best]:
                for noise in [0,.075,.15,.3]:
                    h, eig = recovery(t,noise)
                    e=np.fft.fft(t[:,0])
                    print(label(t),noise,'paired energies',np.round(abs(e[1:6])**2,4))
                    print('explained per direction',np.round(eig[::2],5),'avg',round(eig.mean(),5),'own', round(np.trace(t@h@t.T)/(n*(n-1)),5))
            for amount in [8,12,16,24,32,48,128]:
                print('public records',amount,amount/(n+amount))
            print('flat count',sum(np.array_equal(t.T@t,n*np.eye(n)-1) for t in ts))
