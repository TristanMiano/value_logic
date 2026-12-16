"""A rotating equilibrium of relative positions. Codex (GPT-6), P7-C003."""
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
import sys
from adopt import N,best,utility
from adoption_tests import actual
from measure import table


def run(work):
    a,m=1.25,5.
    phi=np.pi/6.
    phase=np.exp(1j*phi)
    def optimal(t):
        return a*(phase-.5*m*t/(1+m*t)*phase.conjugate())
    def modulus(t):
        return abs(.9+.1*optimal(t))-1.
    assert modulus(.048)>0 and modulus(.05)<0
    t=brentq(modulus,.048,.05,xtol=1.e-15)
    z=.9+.1*optimal(t)
    q=optimal(t)
    assert abs(q)*np.sqrt(t)<.45
    L=2*m*np.roll(np.eye(N),1,axis=1)
    c=.25
    profile=np.sqrt(t)*phase**np.arange(N)
    y=np.stack([profile.real,profile.imag,np.zeros(N)],axis=1)
    base=actual(y*0.,L,c,y*0.,c)
    gain=utility(y,c*L,L)
    assert np.all(gain>0)
    assert abs((actual(y,L,c,y*0.,c)-base)-gain).max()<1.e-12
    g=actual(y,L,c,y,c)
    u=y.copy()
    for i in range(N):
        p=y.copy()
        best(p,L*c,L,i,False)
        u[i]=.9*y[i]+.1*p[i]
    assert np.allclose(u[:,0]+1j*u[:,1],profile*z)
    vote=actual(u,L,c,y,c)-g
    # Neighboring founding tastes affect the number of purchased copies.
    assert (vote>0).all()
    rows=[]
    for n in (0,1,8,16,23,46,68,91,92,128,500):
        v=profile*z**n
        b=np.stack([v.real,v.imag,np.zeros(N)],axis=1)
        assert np.allclose(utility(b,L*c,L),gain)
        # The old holder's final offer versus the new holder's program.
        regret=(actual(y,L,c,y,c)-actual(b,L,c,y,c)).mean()
        rows.append(dict(turn=n,strength=t,step=np.angle(z),radius=abs(q)*np.sqrt(t),
            dot=np.cos(n*np.angle(z)),gain=gain.mean(),private=t/2,
            lowest_vote=vote.min(),highest_vote=vote.max(),first_loss=regret))
    table(work,'traveler',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
