"""Independent calendar-readout checks, plus elementary funding invariants."""
from pathlib import Path
import sys
import numpy as np
from scipy.stats import binom
from renew import BATCH,M,FEE,POLICIES,TIMES,uniforms
from paths import load,summarize
from reserve import base
from persist import preferred


def audit(src,name,n,role):
    # Replay the actual historical receipts for two individuals. The Python
    # code reconstructs counts and wins from choices without using play().
    u,order,_=uniforms(name,101,64,4,TIMES)
    for policy in POLICIES:
        z=load(src,name,n,role,policy)
        summary,choices,bid,ideal,deployed=summarize(z,True)
        counts=z["counts"]
        for i in (0,23):
            m=z["m"][i//8,i%2]
            q=(m[:M]+1)*.5
            cdf=binom.cdf(np.arange(33)[None,:],32,q[:,None])
            restored=np.zeros((M,2),int)
            warm=int(policy!="cold")
            starts=np.array([np.searchsorted(cdf[k],u[i,k]) for k in range(M)])
            restored[:,0]=warm
            restored[:,1]=warm*starts
            np.testing.assert_array_equal(restored,counts[i,0])
            idx=1
            for t,arm in enumerate(z["action"][i]):
                if policy=="greedy":
                    score=(2*restored[:,1]-32*restored[:,0])/(32*restored[:,0]+2)
                    k=order[i,np.argmax(score[order[i]])]
                    expected=k if score[k]>m[-1]+FEE else M
                    assert arm==expected
                if arm<M:
                    restored[arm,0]+=1
                    restored[arm,1]+=np.searchsorted(cdf[arm],u[i,t+M])
                if t+1==TIMES[idx]:
                    np.testing.assert_array_equal(restored,counts[i,idx])
                    idx+=1
            if policy=="greedy":
                state=preferred(counts[i:i+1,-1],z["order"][i:i+1],
                                z["m"][i//8,i%2][None,:],z["t"][i//8,i%2][None,:])
                assert state["choice"][0]==choices.reshape((-1,len(TIMES)))[i,-1]
        if policy=="balanced":
            expected=np.repeat(z["m"][:,:,:M].mean(-1)-z["m"][:,:,M]-FEE,
                               4,axis=0).reshape(64,8).mean(1)
            np.testing.assert_allclose(summary["cumulative"][:,0],expected,atol=1e-9)
    if role:
        m,t,a,_,_,_=base(src,name,n,role)
        # With authority .5 every supervised inversion carries no expected payoff.
        if role==3:
            assert np.count_nonzero(a==0)>0
            np.testing.assert_allclose(m[...,:M][a==0],0.,atol=1e-9)
            np.testing.assert_allclose(t[...,:M][a==0],0.,atol=1e-9)
    print("paired histories and costs agree",name,n,role,flush=True)


if __name__=="__main__":
    for case in (("lines",512,0),("count",64,2),("lines",64,3)):
        audit(Path(sys.argv[1]),*case)
