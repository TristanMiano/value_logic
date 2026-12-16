"""A ballot on a whole rule versus one step. Codex (GPT-6), P7-C003."""
from pathlib import Path
import sys
import numpy as np
from measure import table
from spiral import ANGLES,construct,course,check,vote,DOT,M,C,R,L,A


def run(work):
    initial=construct(ANGLES,0.)
    z,t=course(initial,A,L,DOT,M,C,1024,True)
    w=np.arctan2(z[1,0,1],z[1,0,0])
    phi=np.pi/6
    paid=.5*M*(1+DOT+R**2*np.cos(phi)-C)
    U=1.+paid*np.cos(phi)
    V=paid*np.sin(phi)
    critical=(V-U*np.tan(w/2))/(V+U*np.tan(w/2))
    delta=np.stack([vote(initial,x,M,C,DOT) for x in z[1:]])
    for j in [1,2,3,4,8,13,25,26,128,512]:
        check(initial,z[j])
        assert abs(delta[j-1]-R**2*(U*(np.cos(w*j)-1)+V*np.sin(w*j))).max()<1.e-6
    rows=[]
    for j in [1,2,3,4,5,6,7,8,10,12,13,25,26,32,64,128]:
        end=delta[j-1]
        mean=delta[:j].mean(axis=0)
        rows.append(dict(n=j,low=end.min(),high=end.max(),cumulative=mean.min(),
                         average=mean.mean(),veto=int((mean<0.).any())))
    table(work,'time_vote',rows)
    rows=[]
    for g in [0.,.25,.5,.55,.56,.57,.60,.75,.9,.95]:
        v=R**2*((1.-g)*V*np.sin(w)-(1+g)*U*(1.-np.cos(w)))/(1.-2*g*np.cos(w)+g*g)
        total=(1.-g)*(delta*g**np.arange(1024)[:,None]).sum(axis=0)
        assert abs(v-total).max()<1.e-6
        assert np.array_equal(g<critical,v>0.)
        rows.append(dict(beta=g,first=critical.min(),last=critical.max(),
                         low=v.min(),high=v.max(),agree=(v>0.).mean()))
    table(work,'discount',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
